 1. What is a Chat Model?

        A Chat Model is a LangChain component that connects your application to an LLM.

        For example:
        - Gemini
        - OpenAI
        - Anthropic Claude
        - Groq-hosted models
        Instead of calling each provider's SDK directly, LangChain gives you a common interface.

2.  Why do we call it a common interface?
        Imagine today you are using Gemini, but tomorrow you want to switch to OpenAI.

        Using Gemini SDK
        Your code:
        response = client.models.generate_content(model="gemini-2.5-flash",    contents="What is Python?")



        To switch to OpenAI, you need to change your client initialization, API call, model name and response handling.

        Using LangChain

        With Gemini:
        from langchain_google_genai import ChatGoogleGenerativeAIl
        lm = ChatGoogleGenerativeAI(    model="gemini-2.5-flash")
        response = llm.invoke("What is Python?")


        With OpenAI:
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(    model="gpt-4.1")
        response = llm.invoke("What is Python?")


        Notice something?

        The invocation remains the same:
        response = llm.invoke("What is Python?")



        Only the model initialization and integration change.

        That's what common model interface means.