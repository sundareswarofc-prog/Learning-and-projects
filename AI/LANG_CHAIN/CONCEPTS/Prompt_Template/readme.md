1. What is a Prompt Template?

    A prompt template is a reusable prompt with placeholders.

    Instead of writing a new prompt every time, you create one template and pass different values into it.

    * Without a prompt template:

        question = "Explain Python decorators"

        response = llm.invoke(question)
        print(response.content)

        If you want to ask about FastAPI, you have to change the question manually.

    * With a prompt template:

        from langchain_core.prompts import PromptTemplate

        prompt = PromptTemplate.from_template(
            "Explain {topic} in simple terms with an example."
        )

        question = prompt.format(topic="Python decorators")

        print(question)
          
        * {topic} is a placeholder.
        * PromptTemplate.from_template() creates the reusable template.
        * .format() replaces the placeholder with the value you provide.