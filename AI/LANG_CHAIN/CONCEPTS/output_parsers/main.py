from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.prompts import PromptTemplate


load_dotenv()
parser=StrOutputParser()

client=ChatOpenAI(
    model="gpt-6-luna"
)

# prompt=PromptTemplate.from_template(
#     "what is {question}"
# )

# query=prompt.format(question="life")

# response=client.invoke(query)

# print(parser.invoke(response.content)) #### response.content or response both afre equivalent




json_parser = JsonOutputParser()

response = client.invoke(
    """
    Give me student details about nvdia 

    Return only valid JSON.
    """
)

result = json_parser.invoke(response) #### response.content or response both afre equivalent


print(result)
print(type(result))


######## prompt template with output parser  #########

# prompt = PromptTemplate.from_template(
#     """
#     Give details about the programming language {language}.

#     Return the result as JSON with these keys:
#     language, creator, year, use_cases.

#     Return only valid JSON.
#     """
# )

# question = prompt.format(language="Python")

# response = client.invoke(question)

# result = json_parser.invoke(response)

# print(result)
# print(type(result))


