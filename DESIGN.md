# DESIGN.md

## 1. Agent System Design

### Overview

I implemented a custom agent conforming to the `AgentPort` interface. To simplify development and ensure deterministic behavior during testing, I used a mock agent instead of integrating with an external LLM provider.

### Capabilities Implemented

**1. Conversation Context Handling**

The agent interface receives both the current inbound message and the message history. While the mock agent does not actively use the history, the system is designed to support context-aware reasoning by passing previous messages into the agent.

**2. Error Handling / Fallback Behavior**

The mock agent guarantees a valid response ("HELLO") for every request. This ensures that the system remains stable and predictable even in the absence of external dependencies or potential failures from third-party services.

### Note on LLM Usage

A mock agent was implemented instead of integrating with an external LLM provider such as OpenAI or Anthropic.

This decision was made due to the lack of an available API key and to avoid dependency on external services during development and testing. The mock agent returns a deterministic response, which ensures stability and reproducibility across tests.

The system is designed so that the mock agent can be easily replaced with a real LLM-based implementation without requiring changes to the rest of the architecture, as it adheres to the `AgentPort` interface.

### Extensibility

The current design allows:

* Replacing the mock agent with a real LLM integration
* Adding tool/function calling capabilities
* Implementing memory strategies (e.g., summarization or embeddings)
* Supporting structured outputs

---

## 2. WebSocket Channel Design

### Endpoint

`/ws/chat`

### Architecture Integration

The WebSocket channel is implemented as an adapter that conforms to the `ChannelPort` interface, maintaining consistency with the hexagonal architecture. It connects the WebSocket transport layer with the domain and service layers.

### Message Flow

1. Client sends:

```json
{
  "content": "message text",
  "thread_id": "optional"
}
```

2. The WebSocket adapter:

* Converts the payload into a `Message` domain object
* Sets:

  * `direction = INBOUND`
  * `channel_type = WEBSOCKET`

3. `MessageService`:

* Creates or retrieves the thread
* Stores the inbound message
* Retrieves message history
* Calls the agent
* Stores the outbound message
* Updates thread metadata

4. The adapter sends the response:

```json
{
  "message": {
    "id": "...",
    "body": "...",
    "direction": "outbound",
    "created_at": "...",
    "thread_id": "..."
  }
}
```

### Connection Lifecycle

* Connection is accepted using `websocket.accept()`
* Messages are processed in a continuous loop
* Errors are handled by closing the connection gracefully

### Key Decisions

* Reused `MessageService` to centralize business logic
* Ensured parity between API and WebSocket channels
* Used a simple JSON protocol for communication

---

## 3. Architecture Decisions & Trade-offs

### Hexagonal Architecture

The system follows a ports and adapters pattern:

* **Ports**:

  * `ChannelPort`
  * `AgentPort`

* **Adapters**:

  * API channel
  * WebSocket channel
  * Mock agent

**Benefits:**

* Clear separation of concerns
* Easy to extend or replace components
* Improved testability

---

### Dependency Injection

Dependencies are injected via constructors:

```python
MessageService(channel=..., agent=...)
```

**Trade-off:**

* Simple and explicit
* Could be extended with a dependency injection framework for larger systems

---

### Database Layer

* MongoDB is used with an asynchronous driver
* Pydantic models define domain objects
* `to_bson()` is used for persistence mapping

**Trade-off:**

* Flexible schema design
* Requires careful handling of `ObjectId` in tests

---

### Testing Strategy

**Backend**

* Integration test for `MessageService`
* WebSocket test using FastAPI `TestClient`
* Async mocks (`AsyncMock`) for database and dependencies

**Frontend**

* Component test using Vitest and React Testing Library
* React Query context provided via `QueryClientProvider`

**Trade-off:**

* Focused on core behavior rather than full end-to-end coverage
* Avoids reliance on external systems

---

### LLM Provider Choice

A mock agent was used instead of a real LLM.

**Reasoning:**

* No API key available for external providers
* Ensures deterministic and reproducible tests
* Reduces external dependencies during development

---

## 4. What’s Left / Next Steps

If more time were available, the following improvements would be implemented:

### Agent Enhancements

* Integrate a real LLM provider
* Add:

  * Tool/function calling
  * Structured outputs (JSON schemas)
  * Context window management (summarization or retrieval)

---

### WebSocket Improvements

* Implement reconnection logic on the frontend
* Support streaming responses
* Add authentication and session handling

---

### Frontend Improvements

* Remove polling (`refetchInterval`) and rely fully on WebSocket updates
* Synchronize WebSocket events with React Query cache

---

### Testing

* Add more edge case tests:

  * WebSocket disconnect handling
  * Invalid payload validation
  * Error scenarios

---

### Deployment

* Production-ready Docker setup for frontend and backend
* Use managed MongoDB (e.g., MongoDB Atlas)
* Ensure WebSocket compatibility in hosting environment

---

## Summary

The implementation follows the provided architecture and extends it with a WebSocket channel and a testable agent system. The solution prioritizes modularity, testability, and maintainability while remaining flexible for future enhancements.
