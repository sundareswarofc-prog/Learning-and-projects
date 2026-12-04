from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()
llm=ChatOpenAI(
    model="gpt-6-luna"
)

class MultiplyInput (BaseModel):
    a:int
    b:int
    
def multiply(a:int,b:int):
    return a*b

tool=llm.bind_tools([MultiplyInput])

response=tool.invoke("Multiply 10 with 20")

print(response.tool_calls)
condition=response.tool_calls[0]

# [{'name': 'MultiplyInput', 'args': {'a': 10, 'b': 20}, 'id': 'call_6137d956d4da498fb8baef75347104a0', 'type': 'tool_call'}]

if(condition["name"]=="MultiplyInput"):
    result=multiply(condition["args"]["a"],condition["args"]["b"])
    print(result)


