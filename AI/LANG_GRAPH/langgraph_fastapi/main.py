from fastapi import FastAPI, HTTPException,Request
from langchain_core.messages import HumanMessage
from contextlib import asynccontextmanager
from langgraph.checkpoint.postgres import PostgresSaver
import os


from chatbot import builder
from schemas import ChatRequest, ChatResponse

DB_URI = os.getenv("POSTGRES_URI")

@asynccontextmanager
async def lifespan(app: FastAPI):

    with PostgresSaver.from_conn_string(DB_URI) as checkpointer:

        checkpointer.setup()

        app.state.graph = builder.compile(
            checkpointer=checkpointer
        )

        yield

app=FastAPI(lifespan=lifespan)

@app.post("/chat",response_model=ChatResponse)
def chat(request:ChatRequest,app_request: Request):
    
    graph = app_request.app.state.graph
    thread_id=request.thread_id
    
    config={
        "configurable":{
            "thread_id":thread_id
        }
    }
    
    try:
        result=graph.invoke(
            {
                "messages":[HumanMessage(content=request.message)],
                "user_id":request.user_id
            },
            config=config
        )
        
        answer=result["messages"][-1].content
        return ChatResponse(
            answer=answer,
            thread_id=thread_id
        )
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )