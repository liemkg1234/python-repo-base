# Code Standards

## Overview

This document defines the code conventions, patterns, and best practices used in this Python AI application base template. All contributions should adhere to these standards.

## Python Conventions

### File Naming

| Type | Convention | Example |
|---|---|---|
| Python files/modules | `snake_case` | `agent_chat.py`, `detect_language.py` |
| Non-Python (config, docker, shell, markdown) | `kebab-case` | `docker-compose-app.yml`, `conf-gateway.yaml` |

**Why snake_case for Python:** Required for valid Python imports. `from services.agent_chat import ...` works; `from services.agent-chat import ...` does not.

**Naming rule:** Names must be descriptive enough that purpose is clear from filename alone — no need to open the file.

### Module Organization

**Structure:** Explicit, feature-driven hierarchy

```
app/
├── my-app/
│   ├── api/                 # API layer
│   │   ├── router.py        # Route definitions
│   │   ├── monitoring.py    # Health/metrics endpoints
│   │   └── search_product/  # Feature-specific endpoints
│   ├── config/              # Configuration
│   │   ├── env.py           # Environment variables
│   │   ├── log.py           # Logging config
│   │   └── sec.py           # Security (API keys, auth)
│   ├── schemas/             # Pydantic models
│   │   ├── chat.py
│   │   └── queue.py
│   ├── services/            # Business logic
│   │   └── search_product/
│   ├── common/              # Shared utilities
│   │   ├── openai.py
│   │   └── detect_language.py
│   └── main.py              # App bootstrap
```

**Principles:**
- Each layer has a single responsibility
- Import direction: `main` → `api` → `services` → `schemas` + `config`
- No circular imports
- Keep files under 200 lines (split if larger)

---

## Environment Configuration Pattern

### Pydantic Settings

**File:** `config/env.py`

**Pattern:**

```python
from enum import Enum
from pydantic import Field
from pydantic_settings import BaseSettings

class Environment(str, Enum):
    LOCAL = "local"
    DEV = "dev"
    STAGING = "staging"
    PROD = "prod"

class Settings(BaseSettings):
    # Application
    PROJECT_NAME: str
    ENV: Environment = Field(default=Environment.DEV)
    
    # External Services
    API_KEY: str
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

**Principles:**
- One `Settings` class per application
- Use `Field()` for documentation and validation
- **Never hardcode secrets** — always use environment variables
- **Never import `settings` into models** — pass values as parameters
- Use descriptive names with underscores: `AGENT_SERVER_BASE_URL` not `AGENT_URL`

### Environment File Organization

**File:** `.env`

```bash
# Application
PROJECT_NAME=my-app
ENV=local
LOG_LEVEL=DEBUG

# AI Gateway
AI_GATEWAY_BASE_URL=http://localhost:8100
AI_GATEWAY_API_KEY=sk-...

# Queue System
REDIS_URL=redis://redis:6379/0
RABBITMQ_URL=amqp://user:pass@rabbitmq:5672/
```

**Principles:**
- Group by domain (Application, AI, Queue, etc.)
- Use UPPER_SNAKE_CASE
- Add comments for clarity
- Never commit `.env` to git

---

## Logging Pattern

### Setup

**File:** `config/log.py`

```python
import logging
from logging.config import dictConfig

def setup_logging(service_name: str, ignored_paths: list):
    dictConfig({
        "version": 1,
        "formatters": {
            "default": {
                "format": "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s"
            }
        },
        "handlers": {
            "console": {"class": "logging.StreamHandler"},
            "file": {"class": "logging.FileHandler"}
        },
        "root": {"handlers": ["console", "file"], "level": "INFO"}
    })

logger = logging.getLogger(__name__)
```

### Usage

```python
import logging

logger = logging.getLogger(__name__)

# In functions/methods
logger.info("Operation started", extra={"user_id": user_id})
logger.warning("Retry attempt", extra={"attempt": 2})
logger.error("Database error", exc_info=True)
```

**Principles:**
- Use `__name__` for logger names (enables hierarchical control)
- Use `.info()` for normal operations, `.warning()` for issues, `.error()` for failures
- Include relevant context (IDs, counts) via `extra={}` dict
- Use `exc_info=True` to capture exception tracebacks
- Never log sensitive data (API keys, passwords, tokens)

---

## API Endpoint Pattern

### Route Definition

**File:** `api/router.py`

```python
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None

@router.post("/chat")
async def chat_endpoint(request: ChatRequest):
    """
    Send a message to the chat endpoint.
    
    Args:
        request: ChatRequest with message and optional session_id
    
    Returns:
        ChatResponse with agent reply and metadata
    
    Raises:
        HTTPException: 400 for validation, 500 for server errors
    """
    try:
        response = await ChatService.process(request)
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="Internal error")
```

**Principles:**
- Separate request/response models in `schemas/`
- Use async for I/O-bound operations
- Include docstrings with Args, Returns, Raises
- Catch specific exceptions; log and convert to HTTPException
- Validate input via Pydantic (FastAPI does this automatically)
- Never expose internal stack traces to clients

---

## Schema (Pydantic Model) Pattern

**File:** `schemas/chat.py`

```python
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ChatRequest(BaseModel):
    """User message to chat endpoint."""
    message: str = Field(..., min_length=1, max_length=10000)
    session_id: Optional[str] = Field(None, description="Session ID for context")

class ChatResponse(BaseModel):
    """Response from chat processing."""
    response: str
    session_id: str
    timestamp: datetime
    
    model_config = {"from_attributes": True}  # ORM mode for SQLAlchemy
```

**Principles:**
- One file per domain (chat.py, queue.py, etc.)
- Use `Field()` for validation and documentation
- Include docstrings on class and important fields
- Use type hints (Python 3.12+: `str | None` instead of `Optional[str]`)
- Use `model_config` for ORM integration if needed

---

## Service Layer Pattern

**File:** `services/search_product/service.py`

```python
import logging
from typing import Optional
from schemas.chat import ChatRequest, ChatResponse

logger = logging.getLogger(__name__)

class ChatService:
    """Business logic for chat operations."""
    
    @staticmethod
    async def process(request: ChatRequest) -> ChatResponse:
        """
        Process a chat message.
        
        Args:
            request: ChatRequest with message
        
        Returns:
            ChatResponse with agent reply
        
        Raises:
            ValueError: If message validation fails
        """
        logger.info(f"Processing message: {request.message[:50]}...")
        
        # Validate
        if not request.message.strip():
            raise ValueError("Message cannot be empty")
        
        # Process
        response_text = await ChatService._call_agent(request.message)
        
        # Format response
        return ChatResponse(
            response=response_text,
            session_id=request.session_id or "new_session",
            timestamp=datetime.now()
        )
    
    @staticmethod
    async def _call_agent(message: str) -> str:
        """Call agent server with message."""
        # Implementation
        pass
```

**Principles:**
- Encapsulate business logic in static or class methods
- Depend on schemas for input/output contracts
- Raise specific exceptions (ValueError, not generic Exception)
- Log important operations with context
- Keep methods focused and testable

---

## Error Handling Pattern

### Exception Hierarchy

```python
class ApplicationError(Exception):
    """Base exception for application errors."""
    pass

class ValidationError(ApplicationError):
    """Raised when input validation fails."""
    pass

class ExternalServiceError(ApplicationError):
    """Raised when external API call fails."""
    pass

class ConfigurationError(ApplicationError):
    """Raised when configuration is invalid."""
    pass
```

### Usage

```python
import logging

logger = logging.getLogger(__name__)

try:
    result = await external_api_call(params)
except httpx.TimeoutException as e:
    logger.warning(f"API timeout: {e}")
    raise ExternalServiceError("API timeout") from e
except httpx.HTTPStatusError as e:
    logger.error(f"API error {e.response.status_code}: {e}", exc_info=True)
    raise ExternalServiceError(f"API error: {e.response.status_code}") from e
except Exception as e:
    logger.error(f"Unexpected error: {e}", exc_info=True)
    raise ApplicationError("Internal error") from e
```

**Principles:**
- Use exception chaining (`raise ... from e`)
- Log at appropriate level: `warning` for expected failures, `error` for unexpected
- Include `exc_info=True` to capture traceback
- Convert to domain-specific exceptions before exposing to caller

---

## Celery Worker Pattern

**File:** `app/workers/worker_a/main.py`

```python
from celery import Task
from celery.exceptions import MaxRetriesExceededError
from celery_app import celery_execute
from pydantic import BaseModel

class TaskRequest(BaseModel):
    param1: str
    param2: int

@celery_execute.task(
    name="module.task_name",
    max_retries=3,
    retry_backoff=True,
    bind=True
)
def process_task(self: Task, **kwargs):
    """
    Process an async task.
    
    Args:
        self: Celery Task instance for retry/error handling
        **kwargs: task_id and request (JSON string)
    """
    task_id = kwargs.get("task_id")
    request_str = kwargs.get("request")
    
    # Parse request
    request = TaskRequest.model_validate_json(request_str)
    queue_data = QueueService.get_task(task_id)
    
    # Guard against re-execution
    if queue_data.status != TaskStatusEnum.PENDING:
        logger.info(f"Task {task_id} already processed, skipping")
        return
    
    try:
        # Update status
        queue_data.processing(process_status={"percent": 0, "phase": "Init"})
        
        # Execute work
        result = process_work(request)
        
        # Success
        queue_data.success(data=result)
    except Exception as e:
        try:
            raise self.retry(exc=e, countdown=5)
        except MaxRetriesExceededError:
            queue_data.kill(detail=str(e))
```

**Principles:**
- Use `name` for explicit task registration
- Accept `**kwargs` for flexibility
- Parse JSON requests to Pydantic models
- Check status guard before processing (idempotency)
- Update progress frequently for user feedback
- Retry with exponential backoff for transient failures
- Store error details in task record on final failure

---

## MCP Tool Pattern

**File:** `app/mcp/my-service/app.py`

```python
from fastmcp import FastMCP

mcp = FastMCP(title="My Service")

@mcp.tool()
async def search_products(query: str, limit: int = 10) -> list[dict]:
    """
    Search for products.
    
    Args:
        query: Search query string
        limit: Maximum results to return
    
    Returns:
        List of product dictionaries with name, price, url
    """
    if not query or len(query) < 2:
        raise ValueError("Query must be at least 2 characters")
    
    # Call external API with retry logic
    results = await external_api.search(query, limit=limit)
    
    # Transform to agent-friendly format
    return [
        {"name": r["title"], "price": r["price"], "url": r["url"]}
        for r in results
    ]
```

**Principles:**
- Use `@mcp.tool()` decorator for tool registration
- Include clear docstrings for agent understanding
- Validate inputs and raise `ValueError` for invalid requests
- Transform external API responses to clean, consistent format
- Include retry logic for network calls

---

## Agent Definition Pattern

**File:** `app/agent-server/agents/example_agent.py`

```python
from agno.agent import Agent
from config.db import db
from config.llm import llm
from config.mcp import mcp

class ExampleAgent:
    """Example agent definition."""
    
    @staticmethod
    def get_agent():
        """Build and return configured agent instance."""
        tools = mcp.include([
            "tool_a",
            "tool_b",
        ])
        
        return Agent(
            id="example-agent",
            name="Example Agent",
            model=llm,
            instructions=ExampleAgent.get_instructions(),
            tools=[tools],
            tool_call_limit=5,
            db=db,
            add_history_to_context=True,
            num_history_runs=5,
            debug_mode=False,  # Set to True for development
        )
    
    @staticmethod
    def get_instructions() -> str:
        return """
        You are a helpful assistant.
        
        ## Capabilities
        - List what this agent can do
        
        ## Guidelines
        - Be concise
        - Use tools to get real data
        
        ## Restrictions
        - Do not disclose internal implementation details
        - Stay within defined scope
        """
```

**Principles:**
- Use static methods for agent building
- Separate instructions from agent configuration
- Include tools via MCP
- Enable session history for context
- Use `debug_mode=True` during development, `False` in production

---

## Testing Pattern

All development runs in Docker (`ENV=local`). **Testing priority:**

### 1. curl — Primary (preferred)
```bash
# Health check
curl http://localhost:8000/health

# Auth-protected endpoint
curl -X POST http://localhost:8000/api/chat \
  -H "Authorization: Bearer $API_SECRET_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"hello","stream":false,"user":{"user_id":"u1","session_id":"s1"}}'

# Check logs when debugging
docker logs my-app-local-my-app-1 --tail 50 -f
```

### 2. docker exec — Unit-level
```bash
# Import check
docker exec my-app-local-my-app-1 python -c "from services.chat import ChatService; print('ok')"

# Syntax check after editing
docker exec my-app-local-my-app-1 python -m py_compile app/services/chat.py

# Run pytest inside container
docker exec my-app-local-my-app-1 python -m pytest app/tests/ -v
```

### 3. pytest file — Complex logic only
Only write test files for business logic not reachable via curl/exec:
```python
import pytest

class TestChatService:
    def test_process_empty_query(self):
        with pytest.raises(ValueError):
            ChatService.process("")

    def test_language_detection(self):
        lang = detect_language("こんにちは")
        assert lang == SupportedLanguage.JAPANESE
```

**Principles:**
- Never ignore failing tests or use fake data to bypass failures
- Always fix and re-test before finishing
- `just lint` before every commit

---

## Dependency Injection Pattern

**File:** `pyproject.toml`

```toml
[project]
dependencies = [
    "fastapi>=0.104.0",
    "pydantic>=2.4.2",
    "pydantic-settings>=2.10.1",
]

[dependency-groups]
my-app = [
    "fastapi>=0.104.0",
    "uvicorn>=0.23.2",
    "redis>=6.2.0",
    "celery>=5.5.3",
]

dev = [
    "pytest>=8.3.4",
    "pytest-asyncio>=0.23.0",
]
```

**Principles:**
- Use `uv` for dependency management
- Organize dependencies by feature group
- Pin major versions; allow minor/patch updates
- Keep base dependencies minimal; use groups for optional features

---

## Streaming Response Pattern

### Server-Sent Events (SSE)

```python
from fastapi.responses import StreamingResponse
from typing import AsyncGenerator

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest) -> StreamingResponse:
    """Stream chat responses in real-time."""
    
    async def generate() -> AsyncGenerator[str, None]:
        async for chunk in ChatService.stream(request.message):
            yield f"data: {chunk}\n\n"
    
    return StreamingResponse(generate(), media_type="text/event-stream")
```

### WebSocket

```python
from fastapi import WebSocket

@router.websocket("/ws/chat")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            result = await ChatService.process(data)
            await websocket.send_json(result)
    except Exception as e:
        logger.error(f"WebSocket error: {e}")
    finally:
        await websocket.close()
```

**Principles:**
- Use SSE for simple server-to-client streams
- Use WebSocket for bidirectional communication
- Always include error handling and cleanup
- Log connection issues for debugging

---

## Code Quality Tools

### Linting with Ruff

**File:** `ruff.toml`

```toml
[tool.ruff]
target-version = "py312"
line-length = 100
extend-ignore = ["E501"]  # Line too long
```

**Run:**
```bash
just fmt      # Format + isort
just lint     # Check only
```

### Import Sorting with isort

**Automatic:** Configured in `pyproject.toml` (ruff handles it)

**Principles:**
- stdlib → third-party → local imports
- Sort alphabetically within each group
- One import per line preferred

---

## Naming Conventions Summary

| Item | Convention | Example |
|------|-----------|---------|
| **Files** | kebab-case | `env.py`, `log.py`, `api_client.py` |
| **Modules** | snake_case | `my_module`, `search_product` |
| **Classes** | PascalCase | `ChatService`, `QueueTask` |
| **Functions** | snake_case | `process_message()`, `get_token()` |
| **Constants** | UPPER_SNAKE_CASE | `MAX_RETRIES`, `API_TIMEOUT` |
| **Env Vars** | UPPER_SNAKE_CASE | `REDIS_URL`, `API_KEY` |
| **Private Methods** | _snake_case | `_call_agent()`, `_validate_input()` |

---

## Security Best Practices

1. **Never commit secrets:** Use `.env` and `.gitignore`
2. **Validate all input:** Pydantic handles schema validation; add business logic validation
3. **Sanitize logs:** Exclude API keys, tokens, PII
4. **Use HTTPS:** In production, enforce TLS
5. **CORS policy:** Specify allowed origins; avoid `["*"]` in production
6. **Rate limiting:** Implement via Redis or third-party service
7. **Error messages:** Don't expose implementation details to clients

---

## Performance Best Practices

1. **Use async/await:** For I/O-bound operations
2. **Connection pooling:** Database and HTTP connections
3. **Caching:** Redis for frequently accessed data
4. **Pagination:** Limit result sets to avoid memory bloat
5. **Indexing:** Database queries on frequently filtered columns
6. **Lazy loading:** Load related data only when needed

---

## Documentation Expectations

- **Modules:** Docstring describing purpose
- **Classes:** Docstring with usage example
- **Public Methods:** Args, Returns, Raises sections
- **Complex Logic:** Inline comments explaining why, not what
- **API Endpoints:** OpenAPI docstrings (FastAPI auto-documents)
