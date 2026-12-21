import json

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from langchain_core.messages import (
    HumanMessage,
    SystemMessage
)
from contextlib import asynccontextmanager
from schemas import ChatRequest
from chatbot import graph
from database import checkpointer_context

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        yield
    finally:
        checkpointer_context.__exit__(None, None, None)


app=FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat/stream")
def chat_stream(request: ChatRequest):

    def event_stream():
        
        config={
            "configurable":{
                "thread_id":request.thread_id
            }
        }
        
        previous_state = graph.get_state(config)
        

        print("Previous conversation:")
        print(previous_state.values.get("messages", []))

        # Initial graph input
        inputs = {
            "messages": [
                SystemMessage(
                    content="You are a helpful assistant."
                ),
                HumanMessage(
                    content=request.message
                )
            ]
        }

        # Stream LangGraph message chunks
        for chunk, metadata in graph.stream(
            inputs,
            config=config,
            stream_mode="messages"
        ):
            # Filter chatbot node output
            if metadata.get("langgraph_node") != "chatbot":
                continue

            content = chunk.content

            if isinstance(content, str) and content:

                data = json.dumps({
                    "content": content
                })

                yield f"data: {data}\n\n"

        # Tell frontend streaming is complete
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )