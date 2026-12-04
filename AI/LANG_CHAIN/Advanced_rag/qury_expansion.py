from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm=ChatOpenAI(
    model="gpt-6-luna"
)

parser=StrOutputParser()

query=ChatPromptTemplate.from_template(
    """
Generate three alternative search queries
for the following question.


Return one query per line.

Question: {question}
"""
)

chain=query | llm | parser

query_reponse=chain.invoke({"question":"How does authentication work?"})

print(query_reponse)

