from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langgraph.graph import (
    StateGraph,
    MessagesState,
    START,
    END
)


load_dotenv()
llm=ChatOpenAI(
    model="gpt-6-luna"
)

def func(state:MessagesState):
    response=llm.invoke(state["messages"])
    return{
        "messages":[response]
    }
    
builder=StateGraph(MessagesState)
builder.add_node("func",func)

builder.add_edge(START,"func")
builder.add_edge("func",END)

graph=builder.compile()
response=graph.stream(
    {"messages":[("user","what is langgraph?")]},
    stream_mode="messages"
)

for message,result in response:
    print(message.content)

