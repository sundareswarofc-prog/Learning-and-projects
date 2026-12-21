
import os
from typing import Optional

from dotenv import load_dotenv
from pydantic import BaseModel

from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFaceEmbeddings

from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.postgres import PostgresSaver
from langgraph.store.postgres import PostgresStore


load_dotenv()

DB_URI = os.getenv("POSTGRES_URI")

# 1. Initialize LLM
llm = ChatOpenAI(
    model="gpt-6-luna",
)

# 2. Initialize local embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-small-en-v1.5"
)


# 3. Define structured memory output
class UserMemory(BaseModel):
    name: Optional[str] = None
    learning_language: Optional[str] = None
    career_goal: Optional[str] = None


memory_llm = llm.with_structured_output(UserMemory)


# 4. Define graph state
class ChatState(MessagesState):
    user_id: str


# 5. Chatbot node
def chatbot(state: ChatState, config, *, store):

    user_id = state["user_id"]

    namespace = (user_id, "memories")

    # Get the latest user question
    latest_question = next(
        (
            message.content
            for message in reversed(state["messages"])
            if isinstance(message, HumanMessage)
        ),
        ""
    )

    # Search long-term memories using semantic similarity
    memories = store.search(
        namespace,
        query=latest_question,
        limit=5
    )

    memory_text = "\n".join(
        str(item.value.get("text", ""))
        for item in memories
    )

    system_message = SystemMessage(
        content=f"""
        You are a helpful assistant.

        Relevant information about this user:
        {memory_text}

        Use this information when answering.
        If the information is unavailable, do not invent it.
        """
    )

    response = llm.invoke(
        [system_message] + state["messages"]
    )

    return {
        "messages": [response]
    }


# 6. Memory extraction node
def extract_memory(state: ChatState, config, *, store):

    user_id = state["user_id"]

    namespace = (user_id, "memories")

    # Find the latest HUMAN message, not the AI response
    latest_user_message = next(
        (
            message
            for message in reversed(state["messages"])
            if isinstance(message, HumanMessage)
        ),
        None
    )

    if latest_user_message is None:
        return {}

    # Extract facts from the user's message
    extracted = memory_llm.invoke([
        SystemMessage(
            content="""
            Extract useful user facts explicitly stated
            in the user's message.

            Extract:
            - name
            - learning language
            - career goal

            Do not guess or invent facts.
            Return null for missing information.
            """
        ),
        HumanMessage(content=str(latest_user_message.content))
    ])

    facts = extracted.model_dump()

    # Save or update memories
    for key, value in facts.items():

        if value:

            store.put(
                namespace,
                key,
                {"text": f"{key}: {value}"}
            )

    return {}


# 7. Build graph
builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot)
builder.add_node("extract_memory", extract_memory)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "extract_memory")
builder.add_edge("extract_memory", END)


# 8. Connect PostgreSQL checkpointer and store
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:

    with PostgresStore.from_conn_string(
        DB_URI,
        index={
            "embed": embeddings,
            "dims": 384,
            "fields": ["text"]
        }
    ) as store:

        # Create database tables and indexes on first setup
        checkpointer.setup()
        store.setup()

        # Compile graph with both memory systems
        graph = builder.compile(
            checkpointer=checkpointer,
            
            
            store=store
        )

        # 9. Run chatbot
        user_id = "user_101"

        print("Chatbot started!")
        print("Type thread1 or thread2 to switch conversations.")
        print("Type exit to stop.")

        current_thread = "conversation_101"

        while True:

            question = input("\nYou: ").strip()

            if question.lower() == "exit":
                break

            if question.lower() == "thread1":
                current_thread = "conversation_101"
                print("Switched to Thread 1")
                continue

            if question.lower() == "thread2":
                current_thread = "conversation_202"
                print("Switched to Thread 2")
                continue

            config = {
                "configurable": {
                    "thread_id": current_thread
                }
            }

            result = graph.invoke(
                {
                    "user_id": user_id,
                    "messages": [
                        HumanMessage(content=question)
                    ]
                },
                config=config
            )

            print(
                "\nAssistant:",
                result["messages"][-1].content
            )
