from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_openai import ChatOpenAI

load_dotenv()

client =ChatOpenAI(
    model="gpt-6-luna"
)
parser=JsonOutputParser()

prompt=PromptTemplate.from_template(
    """what is {language}?
    response in  json format that contains these keys 
    language
    creator
    year
    popular_frameworks
    """
)

query=prompt.format(language="python")

response=client.invoke(query)

print(parser.invoke(response))

