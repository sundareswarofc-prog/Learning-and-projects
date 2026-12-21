from typing import TypedDict,Annotated

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from dotenv import load_dotenv

import os

from langgraph.checkpoint.postgres import PostgresSaver


DB_URI = os.getenv("POSTGRES_URI")

load_dotenv()


class ChatState(TypedDict):
    messages:Annotated[list, add_messages]
    user_id:str
    
llm=ChatOpenAI(
    model="gpt-6-luna"
)

def chatbot_node(state):
    reponse=llm.invoke([
        SystemMessage(content="You are a helpful assistant."),
        *state["messages"]
    ])
    return{
        "messages":reponse
    }
    
builder=StateGraph(ChatState)
builder.add_node("chatbot_node",chatbot_node)

builder.add_edge(START,"chatbot_node")
builder.add_edge("chatbot_node",END)

# checkpointer=InMemorySaver()
# graph=builder.compile(
#     checkpointer=checkpointer
# )

