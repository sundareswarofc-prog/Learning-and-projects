from typing import TypedDict,Annotated
import operator
from langgraph.graph import StateGraph, START, END


class MyState(TypedDict):
    message: str


def first_node(state: MyState):
    return {
        "message": "Hello"
    }


def second_node(state: MyState):
    return {
        "message": state["message"] + " World"
    }


builder = StateGraph(MyState)

builder.add_node("first", first_node)
builder.add_node("second", second_node)

builder.add_edge(START, "first")
builder.add_edge("first", "second")
builder.add_edge("second", END)

graph = builder.compile()

result = graph.invoke({
    "message": ""
})

print(result)


#what happens if two nodes update same field parallely


# class State(TypedDict):
#     value: int

# def node_a(state: State):
#     return {"value": 1}

# def node_b(state: State):
#     return {"value": state["value"] + 10}    # wants 11

# def node_c(state: State):
#     return {"value": state["value"] + 100}   # wants 101

# builder = StateGraph(State)
# builder.add_node("a", node_a)
# builder.add_node("b", node_b)
# builder.add_node("c", node_c)

# builder.add_edge(START, "a")
# builder.add_edge("a", "b")   # a -> b
# builder.add_edge("a", "c")   # a -> c  (b and c run in parallel)
# builder.add_edge("b", END)
# builder.add_edge("c", END)

# graph = builder.compile()
# graph.invoke({"value": 0})

# This case you can use Annotated 


class AnnotatedState(TypedDict):
    value: Annotated[int, operator.add]   # reducer: old + new
    
    
def node_a(state: AnnotatedState):
    return {"value": 1}

def node_b(state: AnnotatedState):
    return {"value": 10}

def node_c(state: AnnotatedState):
    return {"value": 100}


builder=StateGraph(AnnotatedState)
builder.add_node("a",node_a)
builder.add_node("b",node_b)
builder.add_node("c",node_c)

builder.add_edge(START,"a")
builder.add_edge("a","b")
builder.add_edge("a","c")
builder.add_edge("b",END)
builder.add_edge("c",END)

graph=builder.compile()

reponse=graph.invoke({
    "value":0
})

print(reponse)



