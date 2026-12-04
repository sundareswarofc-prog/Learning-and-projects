    In-memory history	            Persistent history

    Stored in Python variables       Stored in a database
    Lost after program stops	     Remains after program stops
    Easy to implement                Requires database storage
    Good for learning                Useful for real applications


*  Understand the difference between the databases
    Database	               What it stores
    chroma_db	           Document embeddings and document content
    chat_history.db	          LangGraph conversation checkpoints

* What is a Checkpointer?
    A checkpointer saves the state of a LangGraph application.

    Imagine your conversation state looks like this:
    messages = [    HumanMessage(content="What is Python?"),    AIMessage(content="Python is a programming language.")]



    When the conversation progresses, the state changes:
    messages = [    HumanMessage(content="What is Python?"),    AIMessage(content="Python is a programming language."),    HumanMessage(content="What are its advantages?"),    AIMessage(content="Python is easy to learn.")]



    The checkpointer saves these state changes into SQLite.

    Think of it as an automatic save feature in a document editor.


2. What is SQLite?
    SQLite is a lightweight database that stores information in a local file.

    For example:
    project/
    │
    ├── main.py
    ├── chat_history.db
    └── chroma_db/


    Understand the difference:
    File	Responsibility
    chroma_db/	Stores document embeddings and content
    chat_history.db	Stores conversation checkpoints

    SQLite doesn't require a separate database server. Python applications can use it directly.