from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_classic.chains import (
    create_history_aware_retriever,
    create_retrieval_chain
)
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)
from langchain_core.messages import HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna",
)


text_loader=TextLoader("./documents/python_notes.txt",encoding="utf-8")

text=text_loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

embeddings=HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")

chunks=text_splitter.split_documents(text)

vector_db=Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db",
    collection_name="python_notes"
)


retriever=vector_db.as_retriever(
    search_kwargs={"k":10}
)

contextulaize_prompt=ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Given the conversation history and latest question,
        rewrite the latest question as a standalone question.

        Do not answer the question.

        If the question is already clear, return it unchanged.
        """
    ),

    MessagesPlaceholder("chat_history"),

    ("human", "{input}")

])

history_aware_retriever=create_history_aware_retriever(
  llm,
  retriever,
  contextulaize_prompt
)

qa_prompt=ChatPromptTemplate.from_messages([          ## To rewrite the question
     (
        "system",
        """
        You are a helpful assistant.

        Answer the user's question using the provided context.

        If the answer is not available in the context,
        say that you don't know.

        Context:
        {context}
        """
    ),

    MessagesPlaceholder("chat_history"),

    ("human", "{input}")
])

question_answer_chain=create_stuff_documents_chain(
    llm,
    qa_prompt
)

rag_chain=create_retrieval_chain(
    history_aware_retriever,
    question_answer_chain
)

chat_history = []

while True:
    question=input("you: ")
    
    if(question.lower()=="exit"):
        break
    
    response=rag_chain.invoke({
        "input":question,
        "chat_history":chat_history
    })
    
    # print(response)
    answer=response["answer"]
    
    chat_history.append(HumanMessage(content=question))
    chat_history.append(AIMessage(content=answer))
    
# print(chat_history,"chat_history")
    

    



