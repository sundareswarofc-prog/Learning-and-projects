from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel,Field


load_dotenv()
llm=ChatOpenAI(model="gpt-6-luna")

class struct(BaseModel):
    name: str = Field(description="Product name")
    price: float = Field(description="Product price")
    category: str = Field(description="Product category")
    in_stock: bool = Field(description="Whether the product is available")    
    

structured_response=llm.with_structured_output(struct)

response=structured_response.invoke("The iPhone 17 costs $799. It belongs to Electronics "
    "and is currently available.")
print(response.price)