1. What is an Output Parser?

    When you call an LLM, it usually returns a text response.

    For example:
    response = llm.invoke("Give me three Python frameworks")print(response.content)

    The model might return:
    1. Django
    2. Flask
    3. FastAPI

    But what if you want the response in a specific Python format, such as a list?
    ["Django", "Flask", "FastAPI"]

    This is where Output Parsers are useful.

    An Output Parser helps convert an LLM response into a structured format that your Python application can use.