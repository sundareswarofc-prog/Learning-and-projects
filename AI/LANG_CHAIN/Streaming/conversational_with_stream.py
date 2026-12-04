from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.chains import (
    create_history_aware_retriever,
    create_retrieval_chain
)
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_community.document_loaders import TextLoader 
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.checkpoint.sqlite import SqliteSaver
from langchain_core.output_parsers import StrOutputParser
from langchain_chroma import Chroma
import os
load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

embeddings=HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

extract_text=TextLoader("./documents/python_notes.txt")

text=extract_text.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks=text_splitter.split_documents(text)

output_parser = StrOutputParser()

persist_dir="chroma_db"
if os.path.exists(persist_dir):
    vector_db=Chroma.from_documents(
        embedding=embeddings,
        documents=chunks,
        persist_directory="chroma_db",
        collection_name="python_notes"
    )
else:
    vector_db=Chroma(
                embedding_function=embeddings,
                persist_directory="chroma_db",
                collection_name="python_notes"
            )

retriever=vector_db.as_retriever(
    search_kwargs={"k":5}
)

history_prompt=ChatPromptTemplate.from_messages(
    [
            ("""
     "system",
           
            Given the conversation history and latest question,
            rewrite the latest question as a standalone question.
    
            Do not answer the question.
    
            If the question is already clear, return it unchanged.
        
     
     """),
    MessagesPlaceholder("chat_history"),
    ("""human, {input}
     """)
    ]
)

history_aware_retriever=create_history_aware_retriever(
    llm,
    retriever,
    history_prompt
)

qa_prompt=ChatPromptTemplate.from_messages([
     (
                """
                "system",
                You are a helpful assistant.
        
                Answer the user's question using the provided context.
        
                If the answer is not available in the context,
                say that you don't know.
        
                Context:
                {context}
                """
            ),
        
            MessagesPlaceholder("chat_history"),
        
            ("""human", "{input}""")
]
    
)

create_stuff=create_stuff_documents_chain(
    llm,
    qa_prompt,
    output_parser=output_parser
)

rag_chain=create_retrieval_chain(
    history_aware_retriever,
    create_stuff
)

def rag_node(state:MessagesState):
    messages=state["messages"]
    question=messages[-1].content
    chat_history=messages[:-1]
    answer=""
    # response=rag_chain.invoke({
    #     "input":question,
    #     "chat_history":chat_history
    # })
    
    # answer=response["answer"]
    for chunk in rag_chain.stream({ "input":question, "chat_history":chat_history}):
        
        if "answer" in chunk:

            token = chunk["answer"]

            print(token, end="", flush=True)

            answer += token

    return {
        "messages": [
            AIMessage(content=answer)
        ]
    }
        
    
    # return{
    #     "messages":[AIMessage(content=answer)]
    # }
    
    
builder=StateGraph(MessagesState)
builder.add_node("rag",rag_node)
builder.add_edge(START,"rag")
builder.add_edge("rag",END)

with SqliteSaver.from_conn_string("chat_history.db") as checkpointer:
    graph=builder.compile(checkpointer=checkpointer)
    
    while True:
        question=input("you: ")
        
        if question.lower()=="Exit":
           break
        config={
            "configurable":{
                "thread_id":"user_1"
            }
        }
        for event in graph.stream(
            {
                "messages":[HumanMessage(content=question)]
            },
            config=config,
            stream_mode="updates"
            
        ):
               pass
    





    

    
