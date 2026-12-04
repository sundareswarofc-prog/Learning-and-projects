from Advanced_rag.embedder import embedder_func
from langchain_core.documents import Document


documents = [
    {"content": "FastAPI is a Python web framework.", "category": "python", "level": "beginner"},
    {"content": "React is a JavaScript library.", "category": "javascript", "level": "beginner"},
    {"content": "LangChain helps build LLM applications.", "category": "ai", "level": "advanced"},
]

docs=[Document(
    page_content=d["content"],
        metadata={"category": d["category"], "level": d["level"]},
) for d in documents]

print(docs)

vector_db=embedder_func("metadata_db","documents_notes",docs)

response=vector_db.similarity_search(
    "what is python",
    k=5,
    filter={
        "category":"python"
    }
)


print(response)





   



