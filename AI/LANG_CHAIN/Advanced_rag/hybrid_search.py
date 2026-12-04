from langchain_classic.retrievers import EnsembleRetriever
from langchain_community.retrievers import BM25Retriever
from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from embedder import embedder_func


text_loader=TextLoader("./documents/documents.txt")
text=text_loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

chunks=text_splitter.split_documents(text)

vector_db=embedder_func("./chroma_db","python_notes",chunks)

keyword_search=BM25Retriever.from_documents(chunks)
keyword_search.k=5

vector_search=vector_db.as_retriever(
    search_kwargs={"k":5}
)

result=EnsembleRetriever(
    retrievers=[keyword_search, vector_search],
    weights=[0.5,0.5]
)

# EnsembleRetriever combines results from multiple retrievers.
# ContextualCompressionRetriever filters or reranks retrieved documents to keep the most relevant information.

response=result.invoke("what is python")

for doc in response:
    print(doc.page_content)








