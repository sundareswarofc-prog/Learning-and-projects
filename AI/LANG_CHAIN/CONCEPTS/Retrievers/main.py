from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


text_loader=TextLoader("python_notes.txt")

text=text_loader.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=10,
    chunk_overlap=5
)

chunks=splitter.split_documents(text)

embedder=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

vector_db=Chroma.from_documents(
    collection_name="python_notes.txt",
    persist_directory="chroma_db",
    embedding=embedder,
    documents=chunks
)

retriever=vector_db.as_retriever(
    kwargs={"k":3}
)

response=retriever.invoke("what is python")

# print(response)


# Different Retriever Search Types


# similatrity Search

similarity_retriever = vector_db.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# MMR Search

# MMR stands for Maximum Marginal Relevance.

mmr_retriever = vector_db.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 3,
        "fetch_k": 10
    }
)


# Similarity Score Threshold

# You can also retrieve documents that meet a similarity threshold.

thershold_retriever = vector_db.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.5,
        "k": 3
    }
)


print("similarity_retriever",similarity_retriever,"----------------","mmr_retriever",mmr_retriever,"-------------","thershold_retriever",thershold_retriever)































