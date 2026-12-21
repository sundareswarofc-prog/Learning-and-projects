from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class MyState(TypedDict):
      message:str
      

def node_func(state:MyState):
    return{
        "message":"Hi,Heloooo"
    }
    
builder=StateGraph(MyState)
builder.add_node("func",node_func)
builder.add_edge(START,"func")
builder.add_edge("func",END)

graph=builder.compile()

response=graph.invoke({
    "message": "Hello"
})

print(response)

# Actually, LangGraph supports both TypedDict and Pydantic for defining state schemas.

# The reason we commonly use TypedDict is that LangGraph state is primarily used to manage data flowing between nodes, not necessarily to validate incoming user data.

# TypedDict - no run time error , but it affects on some other area
#   eg: s["name"].lower() (error, if it actually holds the number)
# pydantic - run time error


class MyMessage(TypedDict):
    name:str
    message:str
    age:int
    price:int
    quantity:int
    
def get_content(state:MyMessage):
    print(state,"state")
    return{
        "name":f"welcome,{state['name']}!",
        "age":21
    }
    
def get_age(state:MyMessage):
    return{
        "message":f"His age is,{state['age']}!"
    }
    
builder=StateGraph(MyMessage)
builder.add_node("get_content",get_content)
builder.add_node("get_age",get_age)
builder.add_edge (START,"get_content")
builder.add_edge ("get_content","get_age")
builder.add_edge("get_age",END)

graph=builder.compile()

response=graph.invoke({
    "name":"easwer",
    "age":21
})


def calculate_total(price, quantity):
    return price * quantity

# Nodes can call other Python functions

def calculate_node(state:MyMessage):

    total = calculate_total(
        state["price"],
        state["quantity"]
    )

    return {
        "total": total
    }

