from langgraph.graph import MessagesState,START,END,StateGraph
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv()
llm=ChatOpenAI(
    model="gpt-6-luna"
)

def chatbot(state:MessagesState):
    response=llm.invoke(state["messages"])
    return{
        "messages":[response]
    }
    
builder=StateGraph(MessagesState)
builder.add_node("chatbot",chatbot)
builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

memory=InMemorySaver()   # This creates an in-memory checkpoint storage.

graph=builder.compile(
    checkpointer=memory # By passing checkpointer=memory, we're telling LangGraph to save graph checkpoints during execution.
)

config={
    "configurable":{
        "thread_id":"user_01"
    }
}  # What is thread_id? It identifies a particular conversation.

reponse_1=graph.invoke( {
        "messages": [
            ("user", "My name is ARUN")
        ]
    },
    config=config
)

reponse_2=graph.invoke( {
        "messages": [
            ("user", "What is my name?")
        ]
    },
    config=config
)

reponse_3=graph.invoke( {
        "messages": [
            ("user", "What is my name?")
        ]
    },
    config={
        "configurable":{
            "thread_id":"user_02"
        }
    }
)

response=reponse_3["messages"][-1].content
# print(response)


state = graph.get_state(config)

print(state.values["messages"])


history = graph.get_state_history(config)

for checkpoint in history:
    print(checkpoint.values)


# get_state: inspect the current conversation, display messages, check where the graph is paused
# get_state_history: debugging, auditing, or time travel: pick an older snapshot's config and call graph.invoke(None, old_snapshot.config) to resume or replay from that point
