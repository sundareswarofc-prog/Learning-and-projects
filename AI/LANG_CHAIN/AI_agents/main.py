from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_core.tools import tool
load_dotenv()
llm=ChatOpenAI(
    model="gpt-6-luna"
)

@tool
def multiply(a:int,b:int)-> int:
    """multiply two numbers"""
    return a*b

@tool
def add(a:int,b:int)-> int:
    """Add two numbers"""
    return a+b

tools=[multiply,add]
agent=create_agent(
    model=llm,
    tools=tools,
    system_prompt="you are a mathemetical assistant"
)

reponse=agent.invoke({
    "messages":[{"role": "user", "content": "Multiply 100 by 25 and add 500"}]
})
print(reponse)

# print(reponse["messages"][-1].content[0].text)


# Parameter	Purpose
# model - 	LLM that makes decisions
# tools	-   Functions available to the agent
# system_prompt	- Instructions that guide the agent

# create_agent() creates an agent that can call tools and continue processing their results.