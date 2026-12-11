from langchain_core.messages import RemoveMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_core.messages import HumanMessage, AIMessage
from langgraph.checkpoint.memory import MemorySaver


def chats(state:MessagesState):
    messages=state["messages"][:-1]
    print(messages)
    
def delete_message(state:MessagesState):
    RemoveMessage(state["messages"][3].id)
    

builder=StateGraph(MessagesState)
builder.add_node("chats",chats)
builder.add_node("delete_message",delete_message)
builder.add_edge(START,"chats")
builder.add_edge("chats","delete_message")
builder.add_edge("delete_message",END)

config={
    "configurable":{
        "thread_id":"user_01"
    }
}

graph=builder.compile(checkpointer=MemorySaver())

graph.invoke({"messages":"Hi my name is ARUN"},config=config)
graph.invoke({"messages":"Hi my name is Balan"},config=config)
graph.invoke({"messages":"Hi my name is chepak"},config=config)
graph.invoke({"messages":"Hi my name is Dog"},config=config)
graph.invoke({"messages":"Hi my name is Elephant"},config=config)


# Why we use graph?

# Why not just write normal Python functions?

# You could, for simple cases. But the graph gives you things that are painful to build yourself.

# Branching and loops. With conditional edges, the graph decides at runtime which node runs next. This is how agents work: "if the LLM asked for a tool, go to the tool node, then come back to the LLM; otherwise, finish."

# Memory (persistence). As you just saw, with a checkpointer the graph saves the state after every step. That's what gives your chatbot conversation history across calls, per thread_id.

# Human-in-the-loop. The graph can pause before a node (say, "send email" or "delete data"), wait for a person to approve, and then resume exactly where it stopped. This works because the state is checkpointed.

# Streaming. You can stream output node by node or token by token, so the user sees progress live.

# Debugging and time travel. Because every step is saved, you can inspect the state at any point (get_state, get_state_history) and even resume from an older checkpoint.

