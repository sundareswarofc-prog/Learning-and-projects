import os
from dotenv import load_dotenv
from langgraph.checkpoint.postgres import PostgresSaver

load_dotenv()

DB_URI = os.getenv("POSTGRES_URI")

if not DB_URI:
    raise ValueError("POSTGRES_URI is missing")

# Create PostgreSQL checkpointer
checkpointer_context = PostgresSaver.from_conn_string(
    DB_URI
)

checkpointer = checkpointer_context.__enter__()

# Create checkpoint tables if they don't exist
checkpointer.setup()
