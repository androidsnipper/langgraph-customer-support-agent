# TechTrend Customer Support Agent

AI-powered customer support system built using:

- LangGraph
- Groq LLM
- Streamlit
- SQLite

## Features

- Customer Query Handling
- Human-In-The-Loop Approval
- Conversation Memory
- Conditional Routing
- Chat Interface

## Architecture

User
↓
Streamlit
↓
LangGraph
↓
History Node
↓
Trim Node
↓
HITL Node
↓
LLM / Human Approval
↓
Response

## Run Locally

pip install -r requirements.txt

streamlit run app.py
