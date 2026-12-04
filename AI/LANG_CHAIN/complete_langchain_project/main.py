from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pathlib import Path
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_classic.chains import (
    create_history_aware_retriever,
    create_retrieval_chain
)
from langchain_classic.chains.combine_documents import (
    create_stuff_documents_chain
)
from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)
from langchain_core.messages import (
    HumanMessage,
    AIMessage
)

# human = HumanMessage(content="What is the refund policy?")
# ai = AIMessage(content="Refunds are allowed within 30 days.")

# print(human)

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

BASE=Path(__file__).resolve().parent
chroma_path=BASE/"chroma_db"

embedder=HuggingFaceEmbeddings(
    model="BAAI/bge-small-en-v1.5"
)

vector_db=Chroma(
    embedding_function=embedder,
    collection_name="python_notes",
    persist_directory=str(chroma_path),
)

retriever=vector_db.as_retriever(
    search_kwargs={"k":5}
)


history_prompt=ChatPromptTemplate.from_messages(
       [(
        "system",
        """
        Given the conversation history and latest question,
        rewrite the latest question as a standalone question.

        Do not answer the question.
        If the question is already clear, return it unchanged.
        """
    ),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}")]
)

history_aware_retriever=create_history_aware_retriever(
    llm,
    retriever,
    history_prompt
)

input_prompt=ChatPromptTemplate.from_messages([
     (
        "system",
        """
        You are a helpful assistant.

        Answer the question using only the provided context.

        If the answer is not available in the context,
        say you don't know.

        Context:
        {context}
        """
    ),
    MessagesPlaceholder("chat_history"),
    ("human", "{input}")
])

qa_answer_chain=create_stuff_documents_chain(
    llm,
    input_prompt
)

rag_chain=create_retrieval_chain(
    history_aware_retriever,
    qa_answer_chain
)

chat_history=[]

while True:
    
    question=input("you : ") 
    
    if(question.lower() == "Exit"):
        break
    
    reponse=rag_chain.invoke({
        "chat_history":chat_history,
        "input":question
    })
    
    answer=reponse["answer"]
    
    print("\nAI:", answer)
    print(chat_history)
    
    chat_history.append(AIMessage(content=answer))
    chat_history.append(HumanMessage(content=question))
    
    
    
   