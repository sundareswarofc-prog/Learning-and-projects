from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class states(TypedDict):
    messages:str
    name:str
    
def pending(state:states):
    return{
       "messages":"pending status",
       "name":"lemon"
    }
    
def success(state:states):
    return{
       "messages":"success status"
    }
    
def failure(state:states):
    return{
       "messages":"failure status"
    }
    
builder=StateGraph(states)
builder.add_node("pending",pending)
builder.add_node("success",success)
builder.add_node("failure",failure)

builder.add_edge(START,"pending")
builder.add_edge("pending","success")
builder.add_edge("success","failure")
builder.add_edge("failure",END)

graph=builder.compile()

# for chunks in graph.stream({"messages":"Initial state"}):
#     print(chunks) # defaultly it uses stream_mode="updates"

for chunks in graph.stream({"messages":"Initial state","name":"easwer"},stream_mode="values"):
    print(chunks) # stream_mode="values" returns the all the states including the intial one and the full messagge state
    
    

    