from langgraph.types import interrupt, Command
from typing import TypedDict
from langgraph.graph import StateGraph, START, END

import os
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver

load_dotenv()

DB_URI = os.getenv("POSTGRES_URI")


class StudentState(TypedDict):
    student_id: int
    approved: bool
    status: str
    
def prepare(state: StudentState):
    print(f"Preparing to delete student {state['student_id']}")

    return {
        "status": "Waiting for approval"
    }
    
def approve(state: StudentState):
    decision=interrupt({
         "question": "Do you approve deleting this student?",
         "student_id": state["student_id"]
    })
    return{
        "approved":decision
    }
    

def cancel(state: StudentState):
    print("Deletion cancelled.")

    return {
        "status": "Cancelled"
    }
    
def delete_student(state: StudentState):
    print(f"Student {state['student_id']} deleted successfully!")

    return {
        "status": "Deleted"
    }

def approval_router(state: StudentState):

    if state["approved"]:
        return "delete_student"

    return "cancel"

builder=StateGraph(StudentState)
builder.add_node("prepare",prepare)
builder.add_node("approve",approve)
builder.add_node("cancel",cancel)
builder.add_node("delete_student",delete_student)
builder.add_node("approval_router",approval_router)

builder.add_edge(START,"prepare")
builder.add_edge("prepare","approve")
builder.add_conditional_edges("approve",approval_router)
builder.add_edge("cancel",END)
builder.add_edge("delete_student",END)

config = {
    "configurable": {
        "thread_id": "user_01"
    }
}

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:

    checkpointer.setup()

    graph = builder.compile(checkpointer=checkpointer)

    # First execution
    result = graph.invoke(
        {
            "student_id": 101,
            "approved": False,
            "status": "New request"
        },
        config=config 
    )

   
    graph.invoke(
            Command(resume=True),
            config=config # use the same thread_id as we used on the initial invocation
        )






    
    