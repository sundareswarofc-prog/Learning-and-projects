from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)

from langgraph.graph import StateGraph, START, END,MessagesState
from database import checkpointer

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna",
    streaming=True
)

def chatbot(state:MessagesState):
    messages = [
        SystemMessage(
            content="You are a helpful assistant. "
                    "Remember the conversation history."
        )
    ] + state["messages"]
    
    response=llm.invoke(
        messages
    )
    
    return{
        "messages":[response]
    }

builder=StateGraph(MessagesState)
builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile(checkpointer=checkpointer)
