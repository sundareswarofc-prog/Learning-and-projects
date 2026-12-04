1. What is a Retriever?
    A Retriever is a component that takes a user's question and returns relevant documents.

2. Vector Store vs Retriever
        This is an important difference.
        Vector Store	                                 Retriever
        Stores document embeddings	              Retrieves relevant documents
        Provides similarity search	        Provides a standard retrieval interface
        Can add and delete documents	           Focuses on getting documents
        Example: ChromaDB	                      Example: ChromaDB retriever

3. What does as_retriever() do?

    It converts your ChromaDB vector store into a LangChain Retriever interface.

    k=3 means return the three most relevant documents.

4. Different Retriever Search Types?
     
    * Similarity search
    * MMR Search
    * Similarity Score Threshold


    A. Similarity Search

         Returns the most similar documents.

         for example: 

         retriever = vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 3}
        )

    B. MMR Search

        MMR stands for   Marginal Relevance.

        Imagine ChromaDB retrieves these documents:
        1. Python is a programming language.
        2. Python is used for backend development.
        3. Python is popular for machine learning.


        All three are relevant, but they are quite similar.

        MMR tries to balance:
        - Relevance to the question.
        - Diversity among retrieved documents.
        Example:
         retriever = vector_store.as_retriever(    search_type="mmr",    search_kwargs={        "k": 3,        "fetch_k": 10    })

            Here:
            - fetch_k=10: initially considers 10 candidates.
            - k=3: returns 3 diversified documents.


    C. Similarity Score Threshold

        You can also retrieve documents that meet a similarity threshold.
        retriever = vector_store.as_retriever(    search_type="similarity_score_threshold",    search_kwargs={        "score_threshold": 0.5,        "k": 3    })



        This returns documents whose similarity score meets the threshold.

        Important: This threshold is based on the vector store's relevance-score conversion, not raw ChromaDB distance. The appropriate value depends on your embedding model and distance configuration.