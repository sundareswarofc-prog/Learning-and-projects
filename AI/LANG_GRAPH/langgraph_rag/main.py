
import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.postgres import PostgresSaver


# Environment variables
load_dotenv()

DB_URI = os.getenv("POSTGRES_URI")

if not DB_URI:
    raise ValueError("POSTGRES_URI is missing from .env")


# LLM
llm = ChatOpenAI(model="gpt-6-luna")


# ChromaDB
BASE = Path(__file__).resolve().parent
CHROMA_PATH = BASE / "chroma_db"

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)

vector_db = Chroma(
    embedding_function=embeddings,
    persist_directory=str(CHROMA_PATH),
    collection_name="python_notes"
)

retriever = vector_db.as_retriever(
    search_kwargs={"k": 5}
)


# Graph state
class StateMessage(MessagesState):
    standalone_question: str
    context: str
    sources: list[str]


# 1. Rewrite follow-up question
rewrite_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        Rewrite the latest user question as a standalone question
        using the conversation history.

        If it is already clear, return it unchanged.
        Return only the rewritten question.
        """
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    ("human", "{question}")
])

rewrite_chain = rewrite_prompt | llm | StrOutputParser()


def rewrite_question(state: StateMessage):

    messages = state["messages"]

    previous_messages = messages[:-1]
    latest_question = messages[-1].content

    standalone_question = rewrite_chain.invoke({
        "chat_history": previous_messages,
        "question": latest_question
    })

    return {
        "standalone_question": standalone_question
    }


# 2. Retrieve documents
def retrieval_node(state: StateMessage):

    documents = retriever.invoke(
        state["standalone_question"]
    )

    context = "\n\n".join(
        doc.page_content for doc in documents
    )

    sources = list(dict.fromkeys(
    doc.metadata.get("source", "Unknown")
    for doc in documents
    ))

    return {
        "context": context,
        "sources": sources
    }


# 3. Generate answer using context and history
generation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a helpful Python tutor.

        Answer using only the provided document context.
        Use conversation history to understand follow-up questions.

        If the answer is not available in the context,
        say that you don't have enough information.
        """
    ),
    MessagesPlaceholder(variable_name="chat_history"),
    (
        "human",
        """
        Context:
        {context}

        Question:
        {question}
        """
    )
])

generation_chain = generation_prompt | llm | StrOutputParser()


def generate(state: StateMessage):

    messages = state["messages"]

    previous_messages = messages[:-1]
    latest_question = messages[-1].content

    answer = generation_chain.invoke({
        "chat_history": previous_messages,
        "context": state["context"],
        "question": latest_question
    })

    return {
        "messages": [AIMessage(content=answer)]
    }


# 4. No context found
def no_context(state: StateMessage):

    return {
        "messages": [
            AIMessage(
                content="Sorry, I couldn't find relevant information in your documents."
            )
        ]
    }


# 5. Conditional routing
def context_router(state: StateMessage):

    if state["context"].strip():
        return "generate"

    return "no_context"


# 6. Build graph
builder = StateGraph(StateMessage)

builder.add_node("rewrite_question", rewrite_question)
builder.add_node("retrieval_node", retrieval_node)
builder.add_node("generate", generate)
builder.add_node("no_context", no_context)

builder.add_edge(START, "rewrite_question")
builder.add_edge("rewrite_question", "retrieval_node")

builder.add_conditional_edges(
    "retrieval_node",
    context_router,
    {
        "generate": "generate",
        "no_context": "no_context"
    }
)

builder.add_edge("generate", END)
builder.add_edge("no_context", END)

config = {
        "configurable": {
            "thread_id": "rag-memory-user-01"
        }
    }

# 7. PostgreSQL persistence
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:

    checkpointer.setup()

    graph = builder.compile(
        checkpointer=checkpointer
    )
    
    state = graph.get_state(config)

    messages = state.values["messages"]

    for message in messages:
        print(message.type, ":", message.content)

    

    while True:

        question = input("\nYou: ")

        if question.lower() in ["exit", "quit"]:
            break

        response = graph.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ]
            },
            config=config
        )

        print("\nAssistant:", response["messages"][-1].content)
        print("Sources:", response.get("sources", []))
