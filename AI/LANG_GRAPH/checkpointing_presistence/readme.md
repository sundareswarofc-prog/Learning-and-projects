1. What is checkpointing?

    Checkpointing means saving the graph's state at specific execution points so it can be restored later.

    The chatbot needs access to the previous conversation to answer correctly.

    Without persistence, the graph doesn't automatically remember previous calls to invoke().

    With checkpointing, LangGraph can save and restore conversation state.

2. What is a checkpointer?

    A checkpointer is the component responsible for saving and restoring graph state.

    LangGraph provides different checkpoint storage options:

    Checkpointer	                       Storage	                        Typical usage
    InMemorySaver	                         RAM	                        Learning and testing
    SqliteSaver	                          SQLite database               	Local applications
    PostgresSaver	                       PostgreSQL                    	Production applications

3. What is thread_id?

    It identifies a particular conversation.

4. InMemorySaver
       used for local applications
       * Lost when we restart the application.
  
    from langgraph.checkpoint.memory import InMemorySaver 

5. What is SqliteSaver?
        SqliteSaver is a LangGraph checkpointer that stores graph checkpoints in an SQLite database.

        SQLite is a lightweight database that stores its data in a local file.

        For example:
        langgraph_project/
        │
        ├── main.py
        ├── .env
        └── checkpoints.db


        Here, checkpoints.db stores the graph's checkpoint data.

        Note: SQLite is already included with Python through the standard sqlite3 module. You don't need to install a separate database server.

