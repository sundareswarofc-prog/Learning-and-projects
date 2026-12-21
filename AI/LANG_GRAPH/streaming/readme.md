1. What is streaming in LangGraph?
   
   LangGraph executes the workflow and returns the result after execution finishes.

        But sometimes we want to see the execution while the graph is running, instead of waiting until the end.

        That's where streaming comes in.

        For example, imagine an AI agent with three nodes:
        1. analyze – analyzes the user's question.
        2. search – searches for information.
        3. generate – generates the final answer.
        With normal execution, you receive the final result after all three nodes finish.

        With streaming, you can receive updates as the graph progresses.

2. invoke() vs stream()
    invoke()	                      stream()
    Runs the graph               	Runs the graph
    Returns final result	  Yields updates during execution
    One final response	       Multiple streamed events/chunks

* updates – stream node updates  
   This returns the updates produced by individual nodes.

* values – stream the full state
   This returns the full state after each graph step, rather than only the changes.

* Messages - this gives the llm reponse with metadata (token info)