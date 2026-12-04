In the previous lesson, you learned how to make an LLM return structured data using Pydantic.

Now let's learn something more powerful:

How can an LLM decide when to call a Python function?

For example, suppose a user asks:
What is 100 multiplied by 25?

Normally, an LLM might calculate the answer itself.

But what if you want the LLM to use your actual Python function to perform the calculation?

That's where Tool Calling comes in.

1. What is function calling?
    Function calling allows an LLM to request that your application execute a particular function.

    For example:
        USER

        Calculate 100 × 25


        LLM

        I should call the multiply function with 100 and 25.


        PYTHON FUNCTION

        multiply(100, 25) → 2500


        LLM RESPONSE

        100 × 25 = 2500

2. Difference between structured output and tool calling

        Structured output	                           Tool calling
        Returns data in a defined format	        Requests a function to be executed
        Uses a schema to structure the answer	    Uses a tool schema to describe arguments
        Example: extract product details	        Example: calculate a price
        Doesn't require function execution	        Your application executes the requested function

        One more important distinction: a tool call is a request, not proof that the requested operation succeeded. Your application must validate arguments, execute safely, and handle errors.

Dictionary	                         Custom object
tool_call["name"]	                tool_call.name
Uses keys	                         Uses attributes
dict	                         Usually an instance of a class

Important: In LangChain, response is an AIMessage object, but response.tool_calls is a list of dictionaries. That's why we use dictionary access with ["name"] and ["args"].