1. What is Human-in-the-Loop?
        Human-in-the-Loop (HITL) means an AI workflow pauses and waits for a human decision before continuing.

        For example, imagine you're building an AI agent that can delete student records.

        Without HITL:
        1. User asks: "Delete student 101."
        2. AI decides to delete the record.
        3. The record is deleted immediately.

        With HITL:
        1. User asks: "Delete student 101."
        2. AI prepares the deletion action.
        3. LangGraph pauses and asks for human approval.
        4. A human approves or rejects the action.
        5. LangGraph continues based on that decision.

2. Two important LangGraph concepts
    LangGraph provides two important features for implementing HITL:

    1. interrupt()
      - Pauses graph execution.
      - Sends a question or information to the human.
      - Saves the graph state through the checkpointer.
    2. Command(resume=...)
      - Resumes a paused graph.
      - Passes the human's response back into the workflow.

When resumed, LangGraph re-executes the interrupted node from its beginning, up to the interrupt() call, and then supplies the human's response.