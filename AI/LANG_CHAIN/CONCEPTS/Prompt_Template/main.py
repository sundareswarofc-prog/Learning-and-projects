#### Prompt template

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

prompt=PromptTemplate.from_template(
     "Explain {topic} in simple terms with a Python example."
)

query=prompt.format(topic="fastapi")

response=llm.invoke(query)


print(response.content)


##### chat_prompt_template 

chat_prompt=ChatPromptTemplate.from_messages([
     ("system", "You are a Python programming teacher."),
    ("human", "Explain {topic} in simple terms.")
])

chat_query=chat_prompt.format_messages(
       topic="Python decorators"
)

response = llm.invoke(chat_query)

print(response.content)

