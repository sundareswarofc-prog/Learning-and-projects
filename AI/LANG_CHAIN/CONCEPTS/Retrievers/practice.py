from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

embedder=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

client=Chroma(
    embedding_function=embedder,
    persist_directory="chroma_db",
    collection_name="python_notes.txt"
)

retreiver=client.as_retriever(
    kwargs={"k":5}
)

response=retreiver.invoke("what is python")

print(response)
