from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.tools import tool


load_dotenv()

llm=ChatOpenAI(model="gpt-6-luna")

@tool
def add(a:int,b:int) -> int:
    """Add two numbers."""
    return a+b


@tool
def sub(a:int,b:int)->int:
    """Subtract the second number from the first."""
    return a-b

@tool
def multiply(a:int,b:int)->int:
    """Multiply two numbers."""
    return a*b

fun_tools=[add,sub,multiply]

tools=llm.bind_tools(fun_tools)

reponse=tools.invoke("subtract 10 and 5")
print(reponse.tool_calls)


for tool_call in reponse.tool_calls:
    selected_tool=next(tool for tool in fun_tools if tool.name == tool_call["name"])
    result=selected_tool.invoke(tool_call["args"])
    print(result)
