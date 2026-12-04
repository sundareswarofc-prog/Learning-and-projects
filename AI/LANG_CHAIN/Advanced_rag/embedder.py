from langchain_chroma import Chroma
import os
from langchain_huggingface import HuggingFaceEmbeddings
folder=os.listdir()
embedder=HuggingFaceEmbeddings(
    model="BAAI/bge-small-en-v1.5"
)
def embedder_func(path="",name="",chunks=""):

    if os.path.exists(path):
        reponse=Chroma(
            embedding_function=embedder,
            persist_directory=path,
            collection_name=name,
        )
    else:
        reponse=Chroma.from_documents(
                    embedding=embedder,
                    persist_directory=path,
                    collection_name=name,
                    documents=chunks
                )
    return reponse
            