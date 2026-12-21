
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")


# 1. Create graph state
class ChatState(MessagesState):
    user_id: str


# 2. Create long-term Store
store = InMemoryStore()


# 3. Chatbot node
def chatbot(state: ChatState, config, *, store):

    # Get user ID
    user_id = state["user_id"]

    # Create namespace for this user's memories
    namespace = (user_id, "facts")

    # Retrieve saved long-term memory
    memories = store.search(namespace)

    # Convert memories into text
    memory_text = "\n".join(
        str(item.value)
        for item in memories
    )

    # Create system prompt
    system_message = SystemMessage(
        content=f"""
        You are a helpful assistant.

        Here is what you know about the user:
        {memory_text}

        Use this information when answering questions.
        """
    )

    # Call LLM with conversation history
    response = llm.invoke(
        [system_message] + state["messages"]
    )

    return {"messages": [response]}


# 4. Build graph
builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)


# 5. Compile with checkpointer and Store
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer,
    store=store
)


# 6. Save information to long-term memory
def save_user_memory(user_id, key, value):

    namespace = (user_id, "facts")

    store.put(
        namespace,
        key,
        {"information": value}
    )


# 7. Run chatbot
print("Chatbot started!")
print("Commands: save <fact> | thread1 | thread2 | exit")

user_id = "user_101"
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

    # Save a fact explicitly
    if question.lower().startswith("save "):

        fact = question[5:]

        save_user_memory(
            user_id,
            "fact_" + str(len(store.search((user_id, "facts"))) + 1),
            fact
        )

        print("Memory saved!")
        continue

    config = {
        "configurable": {
            "thread_id": current_thread
        }
    }

    result = graph.invoke(
        {
            "user_id": user_id,
            "messages": [HumanMessage(content=question)]
        },
        config=config
    )

    print("\nAssistant:", result["messages"][-1].content)
