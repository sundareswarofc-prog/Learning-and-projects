from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_classic.chains import (
    create_history_aware_retriever,
    create_retrieval_chain
)
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)
from dotenv import load_dotenv
from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.checkpoint.sqlite import SqliteSaver

load_dotenv()
text_loader=TextLoader("./documents/python_notes.txt")
text=text_loader.load()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

embeddings=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks=text_splitter.split_documents(text)

vector_db=Chroma.from_documents(
    embedding=embeddings,
    documents=chunks,
    persist_directory="chroma_db",
    collection_name="python_notes"
)

retriever=vector_db.as_retriever(
    search_kwargs={"k":5}
)


history_aware_retriever=ChatPromptTemplate.from_messages([
    ("""
     "system",
           
            Given the conversation history and latest question,
            rewrite the latest question as a standalone question.
    
            Do not answer the question.
    
            If the question is already clear, return it unchanged.
        
     
     """),
    MessagesPlaceholder("chat_history"),
    ("""human, {input}
     """)]
    
)

history_chain=create_history_aware_retriever(
    llm,
    retriever,
    history_aware_retriever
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
    
])

qa_retrieval=create_stuff_documents_chain(
    llm,
    qa_prompt
)

rag_chain=create_retrieval_chain(
    history_chain,
   qa_retrieval 
)

def rag_node(state:MessagesState):
    messages=state["messages"]    ## Gets the conversation messages from LangGraph.
    question=messages[-1].content ## get the latest user question
    chat_history=messages[:-1]    ## get the history
    
    response = rag_chain.invoke({
        "input": question,                   ## We pass the question and history to your existing Conversational RAG chain.
        "chat_history": chat_history
    })
    
    answer=response["answer"]
    
    return {
        "messages":[AIMessage(content=answer)]
    }
    
    
builder=StateGraph(MessagesState)
builder.add_node("rag",rag_node)
builder.add_edge(START, "rag")
builder.add_edge("rag",END)

# Code	Meaning
# StateGraph(MessagesState)	Creates a graph that manages messages
# add_node()	Adds our RAG function
# add_edge(START, "rag")	Starts execution at the RAG node
# add_edge("rag", END)	Ends execution after the RAG node

with SqliteSaver.from_conn_string("chat_history.db") as checkpointer:

    graph = builder.compile(
        checkpointer=checkpointer
    )
    
    print("Conversational RAG started!")
    print("Type exit to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break
        response = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config={
                "configurable": {
                    "thread_id": "user_1"
                }
            }
        )
        answer = response["messages"][-1].content
        print("\nAI:", answer)
        
# What happens here?
# 1. SqliteSaver connects to the SQLite database.
# 2. compile(checkpointer=checkpointer) attaches the database to LangGraph.
# 3. LangGraph saves and retrieves conversation checkpoints automatically.




