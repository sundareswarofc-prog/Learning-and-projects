from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class StateType(TypedDict):
    name: str
    marks: int
    result: str
    
def check_marks(state: StateType):

    return {
        "result": "Checking result..."
    }
    
def pass_node(state:StateType):
    return{
        "result":f"{state['name']} passed with mark {state['marks']}"
    }
    
def fail_node(state:StateType):
    return{
         "result":f"{state['name']} failed with mark {state['marks']}"
    }
    
def routing_func(state:StateType):
    if(state["marks"]>35):
        return "pass_node"
    return "fail_node"

            # or

# def routing_func(state:StateType):
#     if(state["marks"]>35):
#         return "pass"
#     return "fail"

builder=StateGraph(StateType)
builder.add_node("check_marks",check_marks)
builder.add_node("pass_node",pass_node)
builder.add_node("fail_node",fail_node)


builder.add_edge(START,"check_marks")

builder.add_conditional_edges(
    "check_marks",
     routing_func,
    # {
    #     "pass":"pass_node",
    #     "fail":"fail_node"
    # }
)

builder.add_edge("pass_node", END)
builder.add_edge("fail_node", END)

graph=builder.compile()

reponse=graph.invoke({
    "name":"Easwer",
    "marks":100
})

print(reponse)

