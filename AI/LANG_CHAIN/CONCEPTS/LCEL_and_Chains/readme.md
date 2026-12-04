What is LCEL?
    LCEL stands for LangChain Expression Language.

    It allows us to connect different LangChain components using the pipe operator (|).

    For example:
    chain = prompt | llm | parser

    This means:
    - First, execute the prompt.
    - Pass its output to the LLM.
    - Pass the LLM response to the parser.