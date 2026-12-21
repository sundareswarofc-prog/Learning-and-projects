from fastapi import FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import Depends, Request
from langchain_core.messages import HumanMessage
from schema import ChatRequest
from auth import get_current_user
from contextlib import asynccontextmanager
from auth import authenticate_user, create_access_token
from langgraph.checkpoint.postgres import PostgresSaver
import os





from chatbot import builder
from schema import ChatRequest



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

@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends()):

    user = authenticate_user(
        form.username,
        form.password
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token({
        "sub": user["username"]
    })

    return {
        "access_token": token,
        "token_type": "bearer"
    }
    




@app.post("/chat")
def chat(
    request: ChatRequest,
    app_request: Request,
    current_user: dict = Depends(get_current_user)
):
    print("current_user",current_user)
    user_id = current_user["user_id"]

    thread_id = request.thread_id

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = app_request.app.state.graph.invoke(
        {
            "messages": [
                HumanMessage(content=request.message)
            ],
            "user_id": user_id
        },
        config=config
    )

    return {
        "answer": result["messages"][-1].content,
        "thread_id": thread_id
    }