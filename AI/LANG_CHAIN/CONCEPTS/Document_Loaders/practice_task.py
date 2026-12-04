from langchain_community.document_loaders import TextLoader 
from langchain_text_splitters import RecursiveCharacterTextSplitter


loader=TextLoader("python_notes.txt")

text=loader.load()

splitter=RecursiveCharacterTextSplitter(
    chunk_size=10,
    chunk_overlap=5
)

print(splitter.split_documents(text))


