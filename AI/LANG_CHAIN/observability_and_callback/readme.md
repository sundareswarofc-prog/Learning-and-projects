    A user reports:
    I asked a question, but the AI took 15 seconds to respond.

    How would you find out:
    - Which LLM call took the most time?
    - Which documents were retrieved?
    - What prompt was sent to the LLM?
    - Did an error occur?
    - How many tokens were consumed?
    This is where callbacks and observability become useful.

1. What are callbacks?
    A callback is a mechanism that allows you to execute additional code when certain events happen during LangChain execution.

    For example:
    - When an LLM starts generating a response.
    - When an LLM finishes generating a response.
    - When a chain starts.
    - When a chain finishes.
    - When an error occurs.
    Think of callbacks as monitoring hooks.
    LangChain application

    Callback events
    Start
    LLM begins execution

    End
    LLM finishes execution

    Error
    Something goes wrong


    Logging / Monitoring

    Execution time, errors, outputs and other events


2. What is Observability?
    Observability means understanding what's happening inside your application by examining its execution data.

    For an LLM application, useful information includes:
    Information	                                         Why it matters
    Input prompt	                            Understand what was sent to the model
    Output response	                              Inspect what the model generated
    Execution time                                  	Identify slow operations
    Token usage                                      	Monitor API consumption
    Errors	                                                Troubleshoot failures
    Retrieved documents	                                    Debug RAG retrieval

    Callbacks help capture events. Observability tools help collect, inspect, and analyze them.

3. What is LangSmith?
    LangSmith is a platform for debugging, tracing, evaluating, and monitoring LLM applications.

    It can show you:
    - Every LLM call.
    - Prompt and response details.
    - Tool execution.
    - Retriever results.
    - Execution time.
    - Errors and token usage, when available.

7. Callbacks vs LangSmith

       Callbacks	                                      LangSmith
    Code-level event handling	                 Observability platform
    You write custom handlers	                 Provides a tracing dashboard
    Useful for custom logging	                 Useful for debugging complete workflows
    Can measure execution time	                 Can inspect chains, retrievers and tools


    on_llm_start(self, serialized, prompts, **kwargs)

    Parameter	                             What it is
    self	                 The handler instance. It's how you store data (like self.start_time) so the other method can read it later.
    serialized	             A dictionary describing the LLM being called (its class name, module path, and config such as model name). Useful for logging which model ran.
    prompts	                 A list of strings, the actual prompt text(s) sent to the model. It's a list because LangChain can batch several prompts in one call.
    **kwargs	             Catch-all for extra keyword arguments LangChain passes, such as run_id, parent_run_id, tags, metadata, and invocation_params.

    on_llm_end(self, response, **kwargs)

    Parameter	                       What it is
    self	                     Same handler instance, so you can read self.start_time set earlier.
    response	                 An LLMResult object holding the model's output: response.generations (the generated text/messages) and response.llm_output (extra info like token                       usage, depending on the provider).
    **kwargs                  	Extra context such as run_id and parent_run_id.