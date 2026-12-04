1. What is LangChain?
    LangChain is a Python framework that helps developers build applications powered by LLMs.

    So far, you've manually connected several packages:
    - Sentence Transformers
    - ChromaDB
    - FlashRank
    - Gemini API
    LangChain provides reusable components and integrations to connect these parts more conveniently.

2. Why do we need LangChain?
    Consider your current RAG application.

    Without LangChain, you manually write code to:
    1. Generate embeddings.
    2. Search ChromaDB.
    3. Rerank documents using FlashRank.
    4. Prepare the prompt.
    5. Send the prompt to Gemini.
    6. Process the response.
    As the application grows, managing all these connections becomes difficult.

    LangChain provides reusable components for many of these operations.

3. Understand the architecture

       * Without LangChain, Your Python code
               You manually connect each package

                Sentence Transformers

                ChromaDB

                FlashRank

                Gemini API



       * With LangChain
                LangChain components

                Reusable integrations and building blocks

                Your LLM application

                LangChain does not replace every package. You can still use ChromaDB, FlashRank and Sentence Transformers alongside it.
            
4. Important LangChain components

        These are the concepts we'll learn:

        <!-- Component	                                                         Purpose -->
            Chat Models	                                              Connect to LLMs such as Gemini
            Prompt Templates	                                            Create reusable prompts
            Output Parsers	                                        Convert model responses into structured output
            Chains (LCEL)	                                               Connect multiple operations
            Document Loaders	                                       Load PDFs, text files and other documents
            Text Splitters	                                                 Split documents into chunks
            Embeddings	                                                          Convert text into vectors
            Vector Stores	                                                Store and search vectors
            Retrievers	                                                    Retrieve relevant documents

        Don't worry if these names are unfamiliar. We'll cover each one with Python examples.

 What is a Chat Model?

        A Chat Model is a LangChain component that connects your application to an LLM.

        For example:
        - Gemini
        - OpenAI
        - Anthropic Claude
        - Groq-hosted models
        Instead of calling each provider's SDK directly, LangChain gives you a common interface.