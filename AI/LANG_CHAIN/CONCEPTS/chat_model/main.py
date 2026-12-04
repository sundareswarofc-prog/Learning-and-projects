from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna",
)

response=llm.invoke("Explain the difference between Python list, tuple and dictionary with examples.")

print(response.content)
