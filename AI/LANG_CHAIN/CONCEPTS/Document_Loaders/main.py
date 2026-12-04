### document loader for document.txt file 

from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader=TextLoader("python_notes.txt", encoding="utf-8")

documents=loader.load()

print(documents)


##### document loader for PDF file 

pdf_loader=PyPDFLoader("pdf-sample_0.pdf")

text=pdf_loader.load()

print(text,"----text----")

### Text splitter 


text = """
Python is a programming language.
FastAPI is a Python framework.
ChromaDB is a vector database.
LangChain helps build LLM applications.
"""

text_Splitter=RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10
)

split=text_Splitter.split_text(text)

print(split[0])

