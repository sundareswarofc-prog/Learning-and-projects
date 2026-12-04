from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool

from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

@tool
def add(a:int,b:int):
    """Add two numbers."""
    return a+b

@tool
def sub(a:int,b:int):
    """Subtract the second number from the first."""
    return a-b

@tool
def mul(a:int,b:int):
    """Multiply two numbers."""
    return a*b

tools=[add,sub,mul]

llm_bind_tools=llm.bind_tools(tools)

def calculate(state:MessagesState):
    
    response=llm_bind_tools.invoke(state["messages"])
    return {
        "messages": [response]
    }
    
tool_node=ToolNode(tools)

builder=StateGraph(MessagesState)
builder.add_node("calculate",calculate)
builder.add_node("tools", tool_node)

builder.add_edge(START,"calculate")
builder.add_conditional_edges("calculate",tools_condition)
builder.add_edge("tools","calculate")

graph=builder.compile()
result = graph.invoke({
    "messages": [
        ("user", "Multiply 100 by 25")
    ]
})

print(result["messages"][-1].content)

