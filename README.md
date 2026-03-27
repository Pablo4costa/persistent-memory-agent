# Persistent Memory Agent 🧠

An AI-powered conversational agent with short and long-term memory capabilities, built for corporate environments.

## Overview

Most AI assistants forget everything when a session ends. This agent remembers important information about users across sessions, making it suitable for real-world corporate deployments where context continuity matters.

## Architecture
```
User → FastAPI (REST API) → Agent (LLM + Memory Manager)
                                        ↓
                              ┌─────────────────┐
                              │   Memory Layer   │
                              └─────────────────┘
                             ↙                   ↘
                        Redis                PostgreSQL
                   (Short-term memory)    (Long-term memory)
                   Session history        Persistent user data
```

## Features

- 🧠 **Persistent memory** across sessions — remembers users between conversations
- ⚡ **Short-term memory** — session history stored in Redis with TTL
- 🗄️ **Long-term memory** — important user data persisted in PostgreSQL
- 🚀 **REST API** — clean FastAPI interface with auto-generated docs
- 🐳 **Docker ready** — full stack runs with a single command
- 🔒 **Secure** — API keys managed via environment variables, never in code

## Tech Stack

| Layer | Technology |
|-------|-----------|
| API | FastAPI + Uvicorn |
| LLM | OpenAI GPT-4o-mini |
| Short-term memory | Redis 7 |
| Long-term memory | PostgreSQL 16 + pgvector |
| Validation | Pydantic v2 |
| Containerization | Docker + Docker Compose |

## Getting Started

### Prerequisites

- Python 3.11+
- Docker Desktop
- OpenAI API key

### Installation

1. Clone the repository
```bash
git clone https://github.com/your-username/persistent-memory-agent.git
cd persistent-memory-agent
```

2. Create and activate virtual environment
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
source venv/bin/activate       # Linux/Mac
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Configure environment variables
```bash
cp .env.example .env
# Edit .env and add your API keys
```

5. Start infrastructure
```bash
docker compose up -d
```

6. Start the server
```bash
uvicorn app.main:app --reload
```

7. Open API docs
```
http://127.0.0.1:8000/docs
```

## API Endpoints

### POST /api/v1/chat
Send a message to the agent.
```json
{
  "user_id": "user-001",
  "session_id": "session-001",
  "message": "Hi! My name is Pablo and I work in DevOps."
}
```

### GET /api/v1/memories/{user_id}
Retrieve all long-term memories for a user.

### DELETE /api/v1/memories/{user_id}/session/{session_id}
Clear the short-term memory for a specific session.

## How Memory Works

1. **User sends a message** → agent loads session history from Redis
2. **Agent checks long-term memory** → injects user context into system prompt
3. **LLM processes the message** → detects important information to remember
4. **Memory is saved** → session updated in Redis, important info persisted in PostgreSQL
5. **Next session** → agent remembers the user automatically

## Project Structure
```
persistent-memory-agent/
├── docker-compose.yml
├── .env.example
├── README.md
├── requirements.txt
├── app/
│   ├── main.py
│   ├── agent/
│   │   ├── core.py
│   │   └── tools.py
│   ├── memory/
│   │   ├── short_term.py
│   │   └── long_term.py
│   └── api/
│       └── routes.py
└── tests/
    └── test_agent.py
```

## License

MIT