# GuruSup Technical Challenge

Full-Stack + AI technical challenge for mid-level engineers.

## Overview

This is a mini messaging system with a pre-built API channel and a simple AI agent. Your task is to extend it with a real-time WebSocket channel and design your own agent system.

## Architecture

```
                    ┌─────────────┐
                    │   Frontend   │
                    │  (React 18)  │
                    └──────┬───────┘
                           │
                    ┌──────▼───────┐
                    │   FastAPI     │
                    │   Backend     │
                    └──┬────────┬──┘
                       │        │
              ┌────────▼──┐  ┌──▼────────┐
              │  Channel   │  │   Agent    │
              │   Port     │  │   Port     │
              │  (ABC)     │  │  (ABC)     │
              └──┬─────┬──┘  └──┬─────┬──┘
                 │     │        │     │
            ┌────▼┐ ┌──▼──┐ ┌──▼──┐ ┌▼────┐
            │ API │ │ WS  │ │Simpl│ │Yours│
            │(done│ │(you)│ │(done│ │(you)│
            └─────┘ └─────┘ └─────┘ └─────┘
```

**Patterns used:**
- Hexagonal architecture (ports & adapters)
- Constructor dependency injection
- Pydantic v2 models with `to_bson()` for MongoDB
- Feature-based frontend structure
- TanStack Query with key factories

## Prerequisites

- Python 3.13+
- Node.js 20+
- An OpenAI API key

## Setup

### 1. Install and Start MongoDB in your local machine

### 2. Backend

```bash
cd backend
cp ../.env.example .env  # Edit with your OPENAI_API_KEY
poetry install
poetry run uvicorn app.main:app --reload --port 8000
```

Verify: `curl http://localhost:8000/health`

### 3. Frontend

```bash
cd frontend
npm install
npm run dev
```

Opens at http://localhost:5173

### 4. Test the API Channel

```bash
./test-api-works.sh
.test-conversation.sh
```

The frontend should show the new thread.

## Project Structure

```
backend/
  app/
    domain/          # Enums and Pydantic models
    channels/        # Channel port + API adapter (pre-built)
    agents/          # Agent port + SimpleAgent (pre-built)
    services/        # MessageService orchestrator
    routes/          # Thread list/detail endpoints
frontend/
  src/
    api/             # Axios client
    components/      # Layout shell
    features/
      threads/       # Data, hooks, and components for threads
```

## Tasks

### Task 1: WebSocket Channel (Backend + Frontend)

Implement a WebSocket channel so users can chat in real-time from the frontend.

**Backend:**
- Create `app/channels/websocket/adapter.py` implementing `ChannelPort`
- Add a WebSocket endpoint at `/ws/chat`
- Messages through WebSocket should create threads and messages just like the API channel
- The agent response should be pushed back through the WebSocket

**Frontend:**
- Replace the placeholder in `ThreadDetail.tsx` with a working chat input
- Connect to the WebSocket endpoint
- Send messages and display responses in real-time
- New messages should appear without polling

**Acceptance criteria:**
- [ ] WebSocket endpoint accepts connections
- [ ] Sending a message creates/updates a thread in MongoDB
- [ ] Agent response is received through WebSocket
- [ ] Frontend chat input sends messages via WebSocket
- [ ] Messages appear in real-time without page refresh
- [ ] Thread list updates to reflect new messages

### Task 2: Agent System Design (Backend)

Design and implement your own agent system. The `SimpleAgent` is intentionally basic. Your system should be more capable.

**Requirements:**
- Create at least one new agent implementing `AgentPort`
- Your agent should demonstrate at least **two** of the following:
  - Tool/function calling
  - Conversation memory or context management
  - Multi-step reasoning
  - Structured output
  - Error handling and fallback behavior
- Write tests for your agent
- Document your design decisions in a brief `DESIGN.md`

**You are free to:**
- Use any LLM provider (OpenAI, Anthropic, etc.)
- Add dependencies as needed
- Create supporting classes or modules
- Define a system prompt strategy
- Add new infra needed

**Acceptance criteria:**
- [ ] New agent implements `AgentPort`
- [ ] Agent demonstrates at least 2 of the listed capabilities
- [ ] Tests cover the key behaviors
- [ ] `DESIGN.md` explains your approach and trade-offs

### Task 3: Testing (Backend + Frontend)

Extend the test suite.

**Backend:**
- Add tests for the WebSocket channel adapter
- Add integration-style tests (with mocked DB) for the message flow

**Frontend:**
- Add at least one test for a component or hook

**Acceptance criteria:**
- [ ] WebSocket adapter has unit tests
- [ ] Message flow has integration tests
- [ ] At least one frontend test exists
- [ ] All tests pass: `poetry run pytest` and `npm run test`

## Running Tests

```bash
# Backend
cd backend
poetry run pytest

# Frontend
cd frontend
npm run test
```


### Task 4: Deploy

Deploy both the backend and frontend to a hosting platform of your choice (e.g., Vercel, Railway, Render, AWS, etc.).

**Requirements:**
- Backend API must be accessible via HTTPS
- Frontend must be deployed and connected to the backend
- WebSocket functionality must work in production
- Provide a live URL for testing

**Deliverables:**
- [ ] Backend deployed and accessible
- [ ] Frontend deployed and functional
- [ ] WebSocket real-time messaging works
- [ ] **Provide the live URL in your submission**

## Time Expectation

This challenge is designed for **1 day**. Focus on quality over completeness. If you run out of time, document what you would do next in your `DESIGN.md`.
