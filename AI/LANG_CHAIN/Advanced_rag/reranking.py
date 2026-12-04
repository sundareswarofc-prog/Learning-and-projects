from flashrank import Ranker
from langchain_community.document_compressors import FlashrankRerank
from langchain_classic.retrievers import ContextualCompressionRetriever
from embedder import embedder_func

vector_db=embedder_func("./chroma_db","python_notes")

rerank=FlashrankRerank(
    top_n=3,
    model="ms-marco-MiniLM-L-12-v2"
    )

reponse=vector_db.as_retriever(
    search_kwargs={"k":3}
)

result=ContextualCompressionRetriever( 
    base_compressor=rerank,
    base_retriever=reponse
)

answer=result.invoke("What is fastApi?")

for doc in answer:
    print(doc.page_content)
