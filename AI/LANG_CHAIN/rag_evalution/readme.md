1. What is RAG evaluation?
    RAG evaluation means testing the quality of two main components:
    1. Retrieval quality — Did we retrieve the correct documents?
    2. Answer quality — Did the LLM generate a correct answer using the retrieved documents?

2. Precision and Recall
    These are two important evaluation metrics.
        Precision
        Precision measures:

        Out of all retrieved documents, how many are relevant?

            Formula:
       
            Precision =Relevant-Retrieved / Total-Retrieved
     

            Example:
            - Retrieved documents: 5
            - Relevant documents: 3
          
              precision = 3/5 = 0.6
              Precision = 60%

        Recall
        Recall measures:

        Out of all relevant documents, how many did we retrieve?

            Formula:
            Recall = Relevant-Retrieved/Total-Relevant

            Example:
            - Total relevant documents: 4
            - Retrieved relevant documents: 3
              Recall = 3/4=0.75

              Recall = 75%
    Difference
    Precision	                                                       Recall
    How many retrieved documents are relevant?	          How many relevant documents were found?
    Avoids irrelevant results                                Avoids missing relevant results
    Higher is generally better                                Higher is generally better

3. Evaluate using RAGAS
    RAGAS is a framework designed to evaluate RAG applications.

    Install it:
    pip install ragas datasets


    RAGAS can evaluate metrics such as:
    - Faithfulness
    - Answer relevancy
    - Context precision
    - Context recall

4. When should you use these metrics?
    Imagine you are developing your own FastAPI RAG application.
    Problem	                                                 Metric to investigate
    Too many irrelevant documents	                              Precision
    Missing important documents	                                   Recall
    Answer contains unsupported information	                      Faithfulness
    Answer doesn't address the question	Answer                       Relevance
    Retrieved context is poor	                                Context Precision
