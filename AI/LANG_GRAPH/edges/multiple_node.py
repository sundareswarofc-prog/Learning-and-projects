from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class OrderState(TypedDict):
    price: int
    quantity: int
    total: int
    discount: int
    final_amount: int
    message: str
    
def calculate_total(state:OrderState):
    total=state["price"]*state["quantity"]
    
    return{
        "total":total
    }

def calculate_discount(state:OrderState):
    discount=state["price"]*10//100
    
    return{
       "discount": discount,
       "final_amount":state["total"]-discount
    }
    
def message_content(state:OrderState):
    return{
        "message":f"Your final amount is {state['final_amount']}"
    }
    
builder=StateGraph(OrderState)
builder.add_node("calculate_total",calculate_total)
builder.add_node("calculate_discount",calculate_discount)
builder.add_node("message_content",message_content)

builder.add_edge(START,"calculate_total")
builder.add_edge("calculate_total","calculate_discount")
builder.add_edge("calculate_discount","message_content")
builder.add_edge("message_content",END)

graph=builder.compile()

response=graph.invoke({
    "price":200,
    "quantity": 3,
    "total": 0,
    "discount": 0,
    "final_amount": 0,
    "message": ""
})

print(response)