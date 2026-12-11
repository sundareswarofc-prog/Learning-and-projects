from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)
from langgraph.checkpoint.postgres import PostgresSaver
import os


load_dotenv()
DB_URI = os.getenv("POSTGRES_URI")

llm=ChatOpenAI(
    model="gpt-6-luna"
)

config = {
    "configurable": {
        "thread_id": "user-1234"
    }
}

def chatbot(state:MessagesState):
    response=llm.invoke(state["messages"])
    return{
        "messages":[response]
    }
    
builder=StateGraph(MessagesState)
builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

config = {
    "configurable": {
        "thread_id": "user_012"
    }
}

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
     checkpointer.setup()   # To create required checkpoint tables and apply migrations
     
     
     
     
     graph=builder.compile(
         checkpointer=checkpointer
     )
     
     reponse=graph.invoke({
         "messages":("user","my name is raj")
         
     },config=config)
     
     print(reponse["messages"][-1].content)
    #  reponse_1=graph.invoke({
    #           "messages":("user","what is the name I said earlier")
    #       },config=config)
     
     
    #  print(reponse_1["messages"][-1].content)
     
