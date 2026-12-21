from langgraph.store.memory import InMemoryStore
from langchain_huggingface import HuggingFaceEmbeddings

embeddings=HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

store=InMemoryStore(
    index={
        "embed":embeddings,
        "dims":384,
        "fields":["text"]
    }
)

namespace=("user_1","terms")

store.put(
    namespace,
    "terms_1",
    {"text":"I enjoy building web applications."}
)

store.put(
    namespace,
    "terms_2",
    {"text":"I am learning React and Python."}
)

store.put(
    namespace,
    "terms_3",
    {"text":"My goal is to become a full-stack developer."}
)

query="What type of applications do I enjoy creating?"
# query="Which programming technologies am I studying?"
# query="What is my career goal?"

result=store.search(
    namespace,
    query=query,
    limit=1
)

for item in result:
    print(item.value)