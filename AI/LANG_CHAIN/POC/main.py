from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()


AI=ChatOpenAI(
      model="gpt-6-luna",
)

parser=StrOutputParser()

extract_text=TextLoader("Javascript.txt",encoding="utf-8")

embedder=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=50
)

text=extract_text.load()

chunks=text_splitter.split_documents(text)

client=Chroma.from_documents(
    embedding=embedder,
    documents=chunks,
    persist_directory="chroma_db",
    collection_name="js_notes"
)


retriever=client.as_retriever(
    kwargs={"k":5}
)

query="what is event loop"
response=retriever.invoke(query)


context= "\n\n".join(
    doc.page_content for doc in response
)

print(context)

prompt=ChatPromptTemplate.from_messages([
     (
        "system",
        """
        You are a helpful Python teacher.

        Answer the question using only the
        provided context.

        If the answer is not available in the
        context, say you don't know.
        """
    ),
     (
        "human",
        """
        Context:
        {context}

        Question:
        {question}
        """
    )
])



chain=prompt | AI | parser

result=chain.invoke(
    {
        "context":context,
        "question": query
    }
)

print(result)









