
from langgraph.store.memory import InMemoryStore
from langchain_huggingface import HuggingFaceEmbeddings

# 1. Load your local embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

store=InMemoryStore(
   index={
     "embed":embeddings,
     "dims":384,
     "fields":["text"]  
   }
)

namespace = ("user_101", "memories")

store.put(
    namespace,
    "fact_1",
    {"text": "I am learning Python"}
)

store.put(
    namespace,
    "fact_2",
    {"text": "I want to become a backend developer"}
)

store.put(
    namespace,
    "fact_3",
    {"text": "I am building a student management API"}
)

results=store.search(
    namespace,
    query="What is my career ambition?",
    limit=2
)

for item in results:
    print(item.score)
