from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class shopping_struct(TypedDict):
    name:str
    amount:int
    status:str
    
def calculate(state:shopping_struct):
    return{
        "status":"calculating..."
    }
    
def eligible_node(state:shopping_struct):
    return{
        "status":"Eligible for free delivery"
    }
    
def not_eligible_node(state:shopping_struct):
    return{
        "status":"Not eligible for free delivery"
    }

def def_condition(state:shopping_struct):
    if state["amount"] > 1500:
        return "eligible_node"
    return "not_eligible_node"

builder=StateGraph(shopping_struct)
builder.add_node("calculate",calculate)
builder.add_node("eligible_node",eligible_node)
builder.add_node("not_eligible_node",not_eligible_node)

builder.add_edge(START, "calculate")
builder.add_conditional_edges(
    "calculate",
    def_condition
)

builder.add_edge("eligible_node",END)
builder.add_edge("not_eligible_node",END)

graph=builder.compile()
response=graph.invoke({
    "name":"easwer",
    "amount":2000
})

print(response)