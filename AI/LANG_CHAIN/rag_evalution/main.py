from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

documents = [
    Document(page_content="Python is a high-level programming language known for simple, readable syntax.",
             metadata={"id": "doc1", "category": "python"}),
    Document(page_content="Python was created by Guido van Rossum and first released in 1991.",
             metadata={"id": "doc2", "category": "python"}),
    Document(page_content="Python is widely used for web development, data science, and automation.",
             metadata={"id": "doc3", "category": "python"}),
    Document(page_content="A list in Python is an ordered, changeable collection written with square brackets.",
             metadata={"id": "doc4", "category": "python"}),
    Document(page_content="Lists can store items of different types and are changed using methods like append and remove.",
             metadata={"id": "doc5", "category": "python"}),
    Document(page_content="A dictionary in Python stores data as key-value pairs inside curly braces.",
             metadata={"id": "doc6", "category": "python"}),
    Document(page_content="A python is also a large, non-venomous snake found in Africa and Asia.",
             metadata={"id": "doc7", "category": "animals"}),
    Document(page_content="Java is a programming language that runs on the Java Virtual Machine.",
             metadata={"id": "doc8", "category": "java"}),
    Document(page_content="LangChain is a framework for building applications with large language models.",
             metadata={"id": "doc9", "category": "ai"}),
    Document(page_content="A vector database stores embeddings so that similar texts can be found quickly.",
             metadata={"id": "doc10", "category": "ai"}),
]

embeddings=HuggingFaceEmbeddings(model="BAAI/bge-small-en-v1.5")

vector_db=Chroma.from_documents(
    embedding=embeddings,
    documents=documents,
    persist_directory="./chroma_db",
    ids=[d.metadata["id"] for d in documents], 
    collection_name="dummy"
)

response=vector_db.as_retriever(
   search_kwargs={"k":5}
)
result=response.invoke("what is python")

for doc in result:
    print(doc.page_content)
    
def calculate_precision(relevant_retrieved, total_retrieved):

    if total_retrieved == 0:
        return 0

    return relevant_retrieved / total_retrieved


def calculate_recall(relevant_retrieved, total_relevant):

    if total_relevant == 0:
        return 0

    return relevant_retrieved / total_relevant


precision = calculate_precision(3, 5)
recall = calculate_recall(3, 4)

print("Precision:", precision)
print("Recall:", recall)

