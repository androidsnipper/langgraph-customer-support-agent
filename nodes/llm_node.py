import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)


def llm_node(state):

    query = state["messages"][-1]

    history = state["user_history"]

    prompt = f"""
You are a professional customer support assistant.

User History:
{history}

Current Question:
{query}

Provide a concise helpful answer.
"""

    response = llm.invoke(prompt)

    state["response"] = response.content

    return state