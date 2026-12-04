1. What is LangGraph?

    LangGraph is a Python framework for building stateful, multi-step AI applications and agents.

    It allows you to control how an AI application works by defining:
    - State – information maintained throughout execution.
    - Nodes – individual functions that perform tasks.
    - Edges – connections that determine which node runs next.
    - Conditional edges – decisions about where execution should go.
    - Persistence – saving application state between executions.

    Think of LangGraph as a way to design and control the workflow of an AI application.

    LangGraph workflow

    Now imagine an AI application that must:
     1. Receive a user question.
     2. Decide whether it needs a tool.
     3. If needed, execute the tool.
     4. Check the tool result.
     5. Decide whether another tool is required.
     6. Generate the final answer.

2. LangChain vs LangGraph
    LangChain                                           	       LangGraph
    Provides components for LLM applications	         Provides workflow orchestration
    Prompts, models, retrievers,tools	                         State, nodes, edges
    Useful for composing chains	                           Useful for complex workflows
    Often sequential	                                     Supports branching and loops
    Can build simple agents                              Can build more controlled stateful agents

    Important: LangChain and LangGraph are not competitors. They work together. You can use LangChain models, prompts, retrievers, and tools inside LangGraph nodes.

    1. State – stores the data used by the workflow.
    2. StateGraph – creates a workflow that operates on that state.

3. What is State?
    State is the shared data that flows through your graph.

    Imagine you're building a student information application.

        State	                                                                       Node
     Holds application data	                                                    Performs a task
     Defined using TypedDict or another supported schema	                       Usually a Python function
     Shared across graph execution	                                        Reads state and returns updates
     Example: name, age	                                                       Example: welcome_node()

4. What is a Node?
    A node is a Python function that performs a particular task inside a LangGraph workflow.

    For example, imagine you're building an AI application that answers questions about Python.

    You could create these nodes:
       Node	                                  Responsibility
    receive_question                       Receives the user's question
    analyze_question                       Understands the question
    retrieve_documents                     Searches relevant documents
    generate_answer	                       Generates the final answer

    Each node performs one specific task.

5. What are Conditional Edges?
    A normal edge always follows a predefined path.

    For example:
    builder.add_edge("check_result", "success")



    This always moves from check_result to success.

    But what if you want:
    - If marks are greater than or equal to 50 → Pass.
    - Otherwise → Fail.

6. What is START?
    START is a special marker that tells LangGraph where execution begins.

7. What is END?
    END is a special marker that tells LangGraph to stop execution.

8. What are set_entry_point() and set_finish_point()?
    These are convenience methods for START and END.

9. How does graph execution work?

    result = graph.invoke({
        "name": "Arun",
        "marks": 80
    })

    LangGraph performs these steps:
     1. Receives the initial state.
     2. Finds the starting node using START.
     3. Executes the first node.
     4. Receives the node's returned updates.
     5. Merges those updates into the existing state.
     6. Follows the connected edge to the next node.
     7. Continues until it reaches END.
     8. Returns the final state.

