from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv()
llm=ChatOpenAI(
    model="gpt-6-luna"
)

messages = [
    "My name is Arun.",
    "I want to learn English.",
    "Teach me nouns.",
    "A noun is a naming word.",
    "Teach me verbs.",
    "A verb describes an action.",
    "Teach me adjectives.",
    "An adjective describes a noun."
]


old_messages = messages[:-4]

recent_messages = messages[-4:]

# print("Old messages:", old_messages)

# print("Recent messages:", recent_messages)


summary_prompt = ChatPromptTemplate.from_template("""
Summarize this conversation.

Keep important information such as:
- User details
- Learning goals
- Topics already covered

Conversation:
{conversation}
""")

summary_chain = summary_prompt | llm | StrOutputParser()

conversation = "\n".join(old_messages)

summary = summary_chain.invoke({
    "conversation": conversation
})

print(summary)

text_generation = ChatPromptTemplate.from_template("""
according to my previous chat I made a summary and 
{summary}
based no this give me the answer to the below question
{question}
""")

retrival=text_generation | llm


reponse=retrival.invoke({
    "summary":summary,
    "question":"what did i learned before"
    
})

# print(reponse.content)

