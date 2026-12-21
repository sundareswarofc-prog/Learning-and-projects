1. what is short-term memory?

    Short-term memory stores information related to a particular conversation.
    For example:
      - User: My name is Arun.
      - User: I am learning Python.
      - User: Explain decorators.
    LangGraph stores these messages using a thread_id and a checkpointer.
     
     config = {
            "configurable": {
                "thread_id": "conversation_101"
            }
        }

     The information is available when you continue the same conversation using the same thread ID.
    
2. What is Long-term memory?
    
    Long-term memory stores information that can be reused across different conversations.

        For example:
          - Conversation 1: My name is Arun.
          - Conversation 2: What programming language am I learning?
        Even if Conversation 2 uses a different thread_id, the chatbot can retrieve the saved information.

. Short-term vs long-term memory
    Feature         	Short-term memory	              Long-term memory
    Scope	             One conversation	           Multiple conversations
    Identification	        thread_id	                   User or namespace
    Storage	               Checkpointer	                         Store
    Example	             Conversation history	           User preferences
    Persistence	          Depends on checkpointer	         Depends on store