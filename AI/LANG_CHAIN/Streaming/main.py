from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

question="what is python?"

response=llm.stream(question)

for chunk in response:
    print(chunk.content,end="",flush=True)
    
    
# Streaming with Prompt Templates and LCEL

prompt=ChatPromptTemplate.from_template(
    "what is {language}?"
)

parser=StrOutputParser()
chain=prompt | llm | parser

response=chain.stream({"language":"Javascript"})

for chunks in response:
    print(chunks,end="",flush=True)


    
    