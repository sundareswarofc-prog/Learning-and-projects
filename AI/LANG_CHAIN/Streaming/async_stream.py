from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader 
from langchain_chroma import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
import asyncio




load_dotenv()

llm=ChatOpenAI(model="gpt-6-luna")

embeddings=HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
text_loader=TextLoader("./documents/python_notes.txt")
text=text_loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

extracted_text=text_splitter.split_documents(text)

vector_db=Chroma.from_documents(
    embedding=embeddings,
    documents=extracted_text,
    persist_directory="chroma",
    collection_name="python_notes"
)

qa_prompt=ChatPromptTemplate.from_template("what is {language}?")

output_parser=StrOutputParser()

chain=qa_prompt | llm | output_parser

async def main():
    async for item in chain.astream({"language":"python"}):
        print(item,end="",flush=True)

asyncio.run(main())


