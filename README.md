# SalesBot - Lead Capture AI Assistant

An AI-powered chatbot that answers product queries about **FlowSync** (a fictional project management SaaS), asks follow-up questions, and captures leads - with dynamic agent behavior powered by the **Agno** framework and Groq's Llama 4 Scout.

## Architecture

```
Browser (React) → POST /chat → FastAPI → Agno Agent → Groq API (tool calling)
                                            ↕                ↕
                                      SQLite Sessions    Tool Execution
                                                        ↕
                                                   MCP Tools
                                              (get_product_info, capture_lead)
                                                        ↕
                                                   SQLite DB (leads)
```

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python FastAPI |
| Agent Framework | **Agno** (tool calling, session memory, agent loop) |
| LLM | Groq (Llama 4 Scout 17B) with native tool calling |
| Frontend | React + Vite + Tailwind CSS |
| Database | SQLite + SQLAlchemy |

## Why Agno?

- **Lightweight & fast** - Agents instantiate 529x faster than LangGraph
- **Built-in tool calling** - Pass Python functions directly as tools
- **Session management** - Persistent conversation history with SQLite storage
- **Pythonic** - No complex abstractions, just clean Python
- **Groq native support** - First-class integration with Groq models

## Quick Start

### 1. Backend

```bash
cd backend
pip install -r requirements.txt

# Create .env with your Groq API key
cp .env.example .env
# Edit .env and add your GROQ_API_KEY (free at https://console.groq.com)

# Run the server
uvicorn app.main:app --reload
```

Backend runs on http://localhost:8000

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on http://localhost:5173

## How It Works

### Agno Agent (core)
The agent is built with the Agno framework which handles:
1. **Tool calling loop** - Automatically executes tools when the LLM requests them
2. **Session memory** - Persists conversation history in SQLite across turns
3. **Tool dispatch** - Routes LLM tool calls to Python functions seamlessly

```python
from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb

sales_agent = Agent(
    model=Groq(id="meta-llama/llama-4-scout-17b-16e-instruct"),
    tools=[get_product_info, capture_lead],
    instructions=SYSTEM_PROMPT,
    db=SqliteDb(db_file="agent_storage.db"),
    add_history_to_context=True,
)
```

### Custom Tools
- **`get_product_info(query)`** - Searches FlowSync knowledge base for relevant product information
- **`capture_lead(name, email, requirement)`** - Saves lead to SQLite database

### Agent Behavior (via system prompt)
- Answers product questions using tool calls (not hardcoded responses)
- Asks follow-up questions naturally (one at a time)
- Captures lead only when all 3 fields are collected through conversation
- Conversational tone, never pushy

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | `/chat` | Send message, get AI response |
| GET | `/leads` | View all captured leads |
| GET | `/health` | Health check |

### POST /chat
```json
// Request
{ "message": "What does FlowSync do?", "session_id": "uuid" }

// Response
{ "reply": "FlowSync is an AI-powered...", "lead": null }
```

## Project Structure

```
Quantumbot/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app + endpoints
│   │   ├── config.py            # Env settings (GROQ_API_KEY)
│   │   ├── agent/
│   │   │   ├── loop.py          # Agno agent setup + run_agent()
│   │   │   └── system_prompt.py # Agent personality & rules
│   │   ├── mcp/
│   │   │   ├── tools.py         # Tool implementations (get_product_info, capture_lead)
│   │   │   └── registry.py      # Tool schemas (for reference)
│   │   ├── models/
│   │   │   ├── database.py      # SQLAlchemy setup
│   │   │   └── lead.py          # Lead ORM model
│   │   └── services/
│   │       └── product_data.py  # FlowSync knowledge base
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── ChatWidget.tsx
│   │   │   ├── MessageBubble.tsx
│   │   │   ├── InputBar.tsx
│   │   │   └── TypingIndicator.tsx
│   │   ├── hooks/useChat.ts
│   │   └── services/api.ts
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Features

- **Agno-powered agent** - Production-grade framework handling tool calling and memory
- **Dynamic behavior** - LLM decides when to use tools, not hardcoded flow
- **Conversation memory** - Multi-turn context persisted via Agno's SQLite session storage
- **Tool calling** - Native function calling through Groq API
- **Polished UI** - Floating chat widget with typing indicator, animations, lead badge
- **Lead persistence** - SQLite storage with admin endpoint to view leads
