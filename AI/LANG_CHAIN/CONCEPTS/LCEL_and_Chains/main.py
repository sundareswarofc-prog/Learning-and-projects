from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

parser=StrOutputParser()

client=ChatOpenAI(
    model="gpt-6-luna"
)

prompt=PromptTemplate.from_template(
    """ what is {language}?"""
)

chain=prompt | client | parser

result=chain.invoke({
    "language":"javascript"
})

print(result)

