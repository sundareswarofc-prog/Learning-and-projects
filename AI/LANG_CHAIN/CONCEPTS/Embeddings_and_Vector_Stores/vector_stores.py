from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma


embedder=HuggingFaceEmbeddings(
    model="BAAI/bge-small-en-v1.5"
)

text_loader=TextLoader("python_notes.txt")
text=text_loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=10,
    chunk_overlap=5
)

chunks=text_splitter.split_documents(text)

vector_store=Chroma.from_documents(
    embedding=embedder,
    documents=chunks,
    collection_name="python_notes",
    persist_directory="./chroma_db"
)

query="what is that python framework to build API?"

response=vector_store.similarity_search(
    query,
    k=3
)

results = vector_store.similarity_search_with_score(
    "What is Python?",
    k=3
)

for doc, score in results:
    print("Document:", doc.page_content)
    print("Distance:", score)

for x in response:
    print(x.page_content)

