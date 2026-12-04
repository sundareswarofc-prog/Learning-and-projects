So far, when we use LangChain, the LLM usually returns a text response.

But in real-world applications, we often need data in a specific format, such as:
    - Product name
    - Product price
    - Product category
    - Availability

2. What is structured output?
    Structured output means asking the LLM to return data that follows a predefined schema.

    For example:
    {
        "name": "iPhone 17",
        "price": 799,
        "category": "Electronics",
        "in_stock": true
    }

3. Compare the three output approaches
    You have already learned StrOutputParser and JsonOutputParser. Let's compare them.
    Approach                          Result
    StrOutputParser()	                Normal Python string
    JsonOutputParser()	            Python dictionary (when valid JSON is returned)
    with_structured_output()	Structured result, such as a Pydantic object

    For application development, with_structured_output() is especially useful when you need predictable fields and validation.
