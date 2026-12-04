from langchain_huggingface import HuggingFaceEmbeddings

############# to embeding a query

embedding_model=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

vector=embedding_model.embed_query(
   "Python is a programming language"
)

print(vector)

############# to embeding a document

documents = [
    "Python is a programming language",
    "FastAPI is a Python framework",
    "React is a JavaScript library"
]

document_vector=embedding_model.embed_documents(documents)

print(document_vector,"-----------document_vector---------")





