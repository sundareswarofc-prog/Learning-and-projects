from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

model=ChatOpenAI(
    model="gpt-6-luna"
)

prompt=PromptTemplate.from_template(
    "Teach me {topic} at {level} level with a practical example."
)

query=prompt.format(topic="python", level="hard")

reponse=model.invoke(query)

print(reponse.content)