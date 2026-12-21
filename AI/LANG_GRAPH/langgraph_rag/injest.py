from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DOCUMENT_PATH = BASE_DIR / "documents" / "python_concepts_guide.txt"
CHROMA_PATH = BASE_DIR / "chroma_db"

embeddings=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

extract_text=TextLoader(str(DOCUMENT_PATH),encoding="utf-8")
plain_text=extract_text.load()

split_text=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks=split_text.split_documents(plain_text)

Chroma.from_documents(
    persist_directory=str(CHROMA_PATH),
    collection_name="python_notes",
    documents=chunks,
    embedding=embeddings
)


