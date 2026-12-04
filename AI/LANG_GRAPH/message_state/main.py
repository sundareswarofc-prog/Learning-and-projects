from langchain_core.messages import AIMessage,HumanMessage
from langgraph.graph import StateGraph, MessagesState, START, END


def chatbot(state:MessagesState):
    last_message=state["messages"][-1]
    response = f"You said: {last_message.content}"
    return{
        "messages":[AIMessage(content=response)]
    }
    
builder=StateGraph(MessagesState)
builder.add_node("chatbot",chatbot)
builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile()

result=graph.invoke({
    "messages":[HumanMessage(content="Hello LangGraph!")]
})

print(result["messages"])

# we can add custom fields to the message state
class ChatState(MessagesState):
    user_name: str
    topic: str
    
def chatbot(state:ChatState):
    last_message=state["user_name"][-1]
    response = f"You said: {last_message.content}"
    return{
        "user_name":[AIMessage(content=response)]
    }
    
builder=StateGraph(ChatState)
builder.add_node("chatbot",chatbot)
builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)

graph=builder.compile()

result=graph.invoke({
    "user_name":[HumanMessage(content="Hello LangGraph custom field!")]
})

print(result["user_name"])
