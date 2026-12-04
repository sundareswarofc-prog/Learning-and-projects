Conversational RAG
1. First, understand the problem with normal RAG
        Imagine you have a Python notes document stored in ChromaDB.

        You ask:

        Question 1: What is Python?

        Your RAG application searches ChromaDB and retrieves relevant documents. The LLM uses those documents to answer:

        Answer 1: Python is a high-level programming language.

        Now you ask:

        Question 2: What are its advantages?

        Here is the problem.

        Your RAG application receives only:
        What are its advantages?


        It searches ChromaDB using that question.

        But ChromaDB doesn't necessarily know what "its" refers to. It could retrieve irrelevant documents.

        This is the limitation of normal RAG: each question is treated independently.

2. How does Conversational RAG solve this?
        Conversational RAG remembers the previous conversation.

        It has three important things:
        Chat History

        Previous questions and answers
        - What is Python?
        - Python is a programming language.


        Question Rewriting

        Converts the follow-up into a complete question

        "What are its advantages?" becomes "What are the advantages of Python?"


        Retriever + LLM

        Searches ChromaDB and generates the answer using retrieved documents


        Now ChromaDB receives a meaningful question:
        What are the advantages of Python?


        It can retrieve the correct documents.