from typing import TypedDict
from langgraph.graph import StateGraph, START, END



class initial_state(TypedDict):
    price:int
    quantity:int
    total: int
    message:str
    
    
def calculate(price,quantity):
    return price*quantity

def node_func(state:initial_state):
    total=calculate(state["price"],state["quantity"])
    return{
        "price":state["price"],
        "quantity":state["quantity"],
        "total":total,
        "message":state["message"]
    }
    
builder=StateGraph(initial_state)
builder.add_node("node_func",node_func)
builder.add_edge(START,"node_func")
builder.add_edge("node_func",END)

graph=builder.compile()

reponse=graph.invoke({
          "price":2,
          "quantity":5,
          "message":"Order calculated successfully"
})
print(reponse)



