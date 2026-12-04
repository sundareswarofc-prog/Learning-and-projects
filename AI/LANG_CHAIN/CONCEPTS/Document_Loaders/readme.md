1. What is a Document Loader?
    A Document Loader reads data from different sources and converts it into a format that LangChain can process.

    For example, you might have:
    - python_notes.txt
    - company_policy.pdf
    - employee_data.csv
    - Website content
    Instead of writing separate extraction logic for every file type, LangChain provides document loaders.

2. What is a Document object?
    LangChain doesn't simply return plain text. It generally returns a Document object.

    A Document contains two important properties:
    - page_content – the actual text.
    - metadata – additional information about the source.

3. What is a Text Splitter?
    Imagine your PDF contains 10,000 words.

    You generally don't want to send the entire document to the LLM for every question.

    Instead, split the document into smaller chunks.

4. RecursiveCharacterTextSplitter
    This is one of the most commonly used splitters for RAG.

    Install:
    pip install langchain-text-splitters


    Example:
    from langchain_text_splitters import RecursiveCharacterTextSplittertext = """Python is a programming language.FastAPI is a Python framework.ChromaDB is a vector database.LangChain helps build LLM applications."""splitter = RecursiveCharacterTextSplitter(    chunk_size=50,    chunk_overlap=10)chunks = splitter.split_text(text)for chunk in chunks:    print(chunk)    print("----------")

    Understand the parameters
    Parameter	          Meaning
    chunk_size=50	    Target maximum chunk size in characters
    chunk_overlap=10    Characters that can overlap between neighboring chunks

    The recursive splitter tries to split at natural boundaries, such as paragraphs, newlines, spaces, and eventually characters.

    This usually preserves meaning better than blindly splitting at fixed character positions.

    (This only splits the plain text)


5. Split Document objects
    Earlier, split_text() accepted a string and returned strings.

    But in a RAG application, we often load Document objects first.

    For that, use split_documents():
    from langchain_community.document_loaders import TextLoaderfrom langchain_text_splitters import RecursiveCharacterTextSplitterloader = TextLoader("python_notes.txt", encoding="utf-8")documents = loader.load()splitter = RecursiveCharacterTextSplitter(    chunk_size=500,    chunk_overlap=50)chunks = splitter.split_documents(documents)for chunk in chunks:    print(chunk.page_content)    print(chunk.metadata)

    Notice something important:

        The metadata from the original document is carried into the resulting chunks.

        This helps identify which file a chunk came from.