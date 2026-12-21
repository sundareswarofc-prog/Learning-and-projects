
from typing import Optional
from dotenv import load_dotenv

from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.store.memory import InMemoryStore
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

llm = ChatOpenAI(model="gpt-6-luna")


# 1. Define structured memory output
class UserMemory(BaseModel):
    name: Optional[str] = None
    learning_language: Optional[str] = None
    career_goal: Optional[str] = None


# 2. Create structured LLM
memory_llm = llm.with_structured_output(UserMemory)


# 3. Define graph state
class ChatState(MessagesState):
    user_id: str


# 4. Create long-term store
store = InMemoryStore()


# 5. Chatbot node
def chatbot(state: ChatState, config, *, store):

    namespace = (state["user_id"], "facts")

    memories = store.search(namespace)

    memory_text = "\n".join(
        str(item.value)
        for item in memories
    )

    system_message = SystemMessage(
        content=f"""
        You are a helpful assistant.

        User information:
        {memory_text}

        Use this information when answering.
        """
    )

    response = llm.invoke(
        [system_message] + state["messages"]
    )

    return {"messages": [response]}


# 6. Memory extraction node
def extract_memory(state: ChatState, config, *, store):

    user_id = state["user_id"]

    # Get the latest user message
    latest_message = state["messages"][-1]

    # Extract useful facts
    extracted = memory_llm.invoke([
        SystemMessage(
            content="""
            Extract only useful personal facts explicitly
            stated by the user.

            Do not guess or invent information.
            Return null for facts not mentioned.
            """
        ),
        HumanMessage(content=str(latest_message.content))
    ])

    namespace = (user_id, "facts")
    print(extracted,"extracted")

    # Save extracted facts
    for key, value in extracted.model_dump().items():

        if value:
            store.put(
                namespace,
                key,
                {"information": value}
            )

    return {}


# 7. Build graph
builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot)
builder.add_node("extract_memory", extract_memory)

builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", "extract_memory")
builder.add_edge("extract_memory", END)


# 8. Compile graph
graph = builder.compile(
    checkpointer=InMemorySaver(),
    store=store
)


# 9. Run chatbot
user_id = "user_101"
thread_id = "conversation_101"

config = {
    "configurable": {
        "thread_id": thread_id
    }
}

print("Chatbot started! Type exit to stop.")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "user_id": user_id,
            "messages": [HumanMessage(content=question)]
        },
        config=config
    )

    print("\nAssistant:", result["messages"][-1].content)
