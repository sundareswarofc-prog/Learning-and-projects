from pathlib import Path
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parent
embedder=HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")

texts=TextLoader(BASE_DIR/"documents/documents.txt")
extract_text=texts.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)
chunks=splitter.split_documents(extract_text)

vector_db=Chroma.from_documents(
    persist_directory="./chroma_db",
    collection_name="python_notes",
    documents=chunks,
    embedding=embedder
)

print(vector_db)

