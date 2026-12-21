
import os
from typing import TypedDict

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import (
    HumanMessage,
    SystemMessage,
    RemoveMessage
)
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv()

# Initialize LLM
llm = ChatOpenAI(model="gpt-6-luna")


# 1. Define graph state
class ChatState(MessagesState):
    summary: str


# 2. Create summarization chain
summary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a conversation summarizer.

        Combine the previous summary and the new conversation.
        Preserve important facts, user preferences, and topics discussed.
        Keep the summary short and clear.
        """
    ),
    (
        "human",
        """
        Previous summary:
        {previous_summary}

        New conversation:
        {conversation}

        Create an updated summary.
        """
    )
])

summary_chain = summary_prompt | llm | StrOutputParser()


# 3. Chatbot node
def chatbot(state: ChatState):

    messages = state["messages"]
    summary = state.get("summary", "")

    system_message = SystemMessage(
        content=f"""
        You are a helpful chatbot.

        Previous conversation summary:
        {summary}

        Use this summary to understand earlier conversations.
        Answer the user's latest question.
        """
    )

    response = llm.invoke(
        [system_message] + messages
    )

    return {
        "messages": [response]
    }


# 4. Check whether summarization is required
def should_summarize(state: ChatState):

    messages = state["messages"]

    # Trigger summarization when there are more than 6 messages
    if len(messages) > 6:
        return "summarize"

    return "end"


# 5. Summarization node
def summarize_conversation(state: ChatState):

    messages = state["messages"]

    # Keep the latest 6 messages
    old_messages = messages[:-6]

    if not old_messages:
        return {}

    # Convert old messages into readable text
    conversation = "\n".join(
        f"{message.type}: {message.content}"
        for message in old_messages
    )

    # Include previous summary to avoid losing older information
    previous_summary = state.get("summary", "")

    # Generate updated summary
    updated_summary = summary_chain.invoke({
        "previous_summary": previous_summary,
        "conversation": conversation
    })

    # Remove summarized messages
    delete_messages = [
        RemoveMessage(id=message.id)
        for message in old_messages
    ]

    return {
        "summary": updated_summary,
        "messages": delete_messages
    }


# 6. Build graph
builder = StateGraph(ChatState)

builder.add_node("chatbot", chatbot)
builder.add_node("summarize", summarize_conversation)

builder.add_edge(START, "chatbot")

builder.add_conditional_edges(
    "chatbot",
    should_summarize,
    {
        "summarize": "summarize",
        "end": END
    }
)

builder.add_edge("summarize", END)


# 7. Add checkpointing
checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)


# 8. Run chatbot
config = {
    "configurable": {
        "thread_id": "user_01"
    }
}

print("Chatbot started! Type 'exit' to stop.\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=question)
            ]
        },
        config=config
    )

    print("\nAssistant:", result["messages"][-1].content)

    print("\nCurrent message count:", len(result["messages"]))

    print("Current summary:", result.get("summary", ""))

    print("-" * 50)
