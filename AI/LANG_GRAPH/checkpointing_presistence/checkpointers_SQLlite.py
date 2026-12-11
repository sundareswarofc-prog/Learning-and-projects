from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)

from langgraph.checkpoint.sqlite import SqliteSaver


load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

def chatbot(state:MessagesState):
    response=llm.invoke(state["messages"])
    return{
        "messages":[response] # automatically knows it is a AI message
    }
    
builder=StateGraph(MessagesState)
builder.add_node("chatbot",chatbot)

builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

config = {
    "configurable": {
        "thread_id": "user-1"
    }
} 

with SqliteSaver.from_conn_string("checkpoints.db") as checkpointer:
    
     graph=builder.compile(checkpointer=checkpointer)
     
    #  reponse=graph.invoke({
    #      "messages":[("user", "My name is Arun.")]
    #  },
    #      config=config)
    #  print("messages",reponse["messages"][-1].content)
     reponse=graph.invoke({
              "messages":[("user", "what is my name?")]
          },
              config=config)
     print("messages",reponse["messages"][-1].content)