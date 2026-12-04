from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from google import genai

load_dotenv()
client = genai.Client(api_key="YOUR_API_KEY")

response = client.models.generate_content(
    model="gemini-flash-latest",
    contents="Explain Python decorators"
)

print(response.text)




# Initialize Gemini through LangChain
llm = ChatGoogleGenerativeAI(
    model="gemini-flash-latest",
    temperature=0
)

# Send a question
response = llm.invoke(
    "Explain Python decorators in simple terms"
)

# Print response
print(response.content)
