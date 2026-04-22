# Development Guide

Practical how-to for common development tasks in this project.

---

## Table of Contents

1. [Add a new library](#1-add-a-new-library)
2. [Add a new env variable](#2-add-a-new-env-variable)
3. [Add a new API endpoint](#3-add-a-new-api-endpoint)
4. [Add a new Agno agent](#4-add-a-new-agno-agent)
5. [Add a new MCP tool](#5-add-a-new-mcp-tool)
6. [Add a new Celery worker task](#6-add-a-new-celery-worker-task)
7. [Add a new cronjob](#7-add-a-new-cronjob)
8. [Add a new LLM model to gateway](#8-add-a-new-llm-model-to-gateway)
9. [SSE Streaming pattern](#9-sse-streaming-pattern)
10. [Router per ENV pattern](#10-router-per-env-pattern)
11. [Database migrations (Alembic)](#11-database-migrations-alembic)
12. [Security scans](#12-security-scans)

---

## 1. Add a new library

### Step 1 — Add to `pyproject.toml`
```toml
[dependency-groups]
my-app = [
    ...
    "new-library>=1.0.0",   # add to the correct group
]
```

| Service | Group name |
|---|---|
| `app/my-app/` | `my-app` |
| `app/my-app-ui/` | `my-app-ui` |
| `app/agent-server/` | `agent-server` |
| `app/mcp/my-service/` | `mcp-my-service` |
| DB migrations | `alembic` |

### Step 2 — Sync and rebuild
```bash
just install       # update .venv
just dependency    # regenerate requirements.txt for all services
just start         # rebuild Docker images with new requirements.txt
```

> **Why rebuild?** Containers use `requirements.txt` baked into the image at build time. Volume mounts only hot-reload Python source code, not installed packages.

---

## 2. Add a new env variable

### Step 1 — Add to `.env.example`
```bash
# My Feature
MY_NEW_KEY=ADD_KEY
```

### Step 2 — Add to `config/env.py`
```python
class Settings(BaseSettings):
    ...
    # My Feature
    MY_NEW_KEY: str
```

### Step 3 — Add to `.env` locally
```bash
MY_NEW_KEY=actual_value
```

### Step 4 — Use in code
```python
from config.env import settings

value = settings.MY_NEW_KEY
```

> Never access `os.environ.get()` directly — always go through `settings`.

---

## 3. Add a new API endpoint

### File structure
```
app/my-app/
├── api/my_feature/
│   └── my_endpoint.py      # router + endpoint handler
├── schemas/
│   └── my_feature.py       # request/response models
└── services/my_feature/
    └── my_service.py        # business logic
```

### Schema (`schemas/my_feature.py`)
```python
from pydantic import BaseModel, Field

class MyRequest(BaseModel):
    param: str = Field(..., min_length=1)
    user_id: str

class MyResponse(BaseModel):
    result: str
```

### Endpoint (`api/my_feature/my_endpoint.py`)
```python
import logging
from fastapi import APIRouter, HTTPException
from schemas.my_feature import MyRequest, MyResponse
from services.my_feature.my_service import MyService

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/my-endpoint")
async def my_endpoint(request: MyRequest) -> MyResponse:
    try:
        return await MyService.process(request)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.exception(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Internal error")
```

### Register in `api/router.py`
```python
from api.my_feature import my_endpoint

# Inside the correct ENV block:
router.include_router(
    my_endpoint.router,
    tags=["My Feature"],
    prefix="/my-feature",
    dependencies=[Depends(get_api_key)]
)
```

### Test
```bash
curl -X POST http://localhost:8000/api/my-feature/my-endpoint \
  -H "Authorization: Bearer $API_SECRET_KEY" \
  -H "Content-Type: application/json" \
  -d '{"param": "hello", "user_id": "u1"}'
```

---

## 4. Add a new Agno agent

### Step 1 — Create agent file (`app/agent-server/agents/my_agent.py`)
```python
import os
from textwrap import dedent
from agno.agent import Agent
from config.db import db
from config.llm import llm
from config.mcp import mcp
from config.tracing import init_tracing

class MyAgent:
    @staticmethod
    def get_agent():
        tools = mcp.include(["tool_a", "tool_b"])
        init_tracing()

        return Agent(
            id=os.environ.get("MY_AGENT_ID"),
            name="My Agent",
            model=llm,
            instructions=MyAgent.get_instructions(),
            tools=[tools],
            tool_call_limit=5,
            store_tool_results=False,
            db=db,
            add_history_to_context=True,
            num_history_runs=5,
            debug_mode=True,   # set False in production
        )

    @staticmethod
    def get_instructions() -> str:
        return dedent("""
        You are a helpful assistant.

        ## Capabilities
        - Describe capabilities here.

        ## Restrictions
        - Stay within scope.
        """)
```

### Step 2 — Add env var
```bash
# .env
MY_AGENT_ID=my-agent-v1
```
```python
# config/env.py (agent-server has its own config)
MY_AGENT_ID: str
```

### Step 3 — Register in agent server `main.py`
```python
from agents.my_agent import MyAgent
# Register alongside existing agents
```

### Step 4 — Test
```bash
# Via my-app → agent-server call:
curl -X POST http://localhost:8000/api/chat \
  -H "Authorization: Bearer $API_SECRET_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query":"test","stream":false,"user":{"user_id":"u1","session_id":"s1"}}'

# Or directly to agent-server:
curl -X POST http://localhost:8001/agents/my-agent-v1/runs \
  -H "Authorization: Bearer $AGENT_SERVER_API_KEY" \
  -F "message=hello" \
  -F "stream=false"
```

---

## 5. Add a new MCP tool

### Edit `app/mcp/my-service/app.py`
```python
@mcp.tool()
async def my_tool(param: str, limit: int = 10) -> list[dict]:
    """
    Describe what this tool does — agents read this docstring.

    Args:
        param: Description of param
        limit: Max results

    Returns:
        List of result dicts
    """
    if not param:
        raise ValueError("param cannot be empty")

    response = await api_client.get("/endpoint", params={"q": param, "limit": limit})
    response.raise_for_status()
    return response.json()
```

### Register in agent
```python
# agents/my_agent.py
tools = mcp.include([
    "my_tool",    # must match function name
    "other_tool",
])
```

### Rebuild and test
```bash
just start

# Check tool is registered
curl http://localhost:8000/mcp/tools  # MCP gateway endpoint
```

---

## 6. Add a new Celery worker task

### Step 1 — Add task to `app/workers/worker_a/main.py`
```python
from celery.exceptions import MaxRetriesExceededError
from base.service import QueueService

@celery_execute.task(
    name="worker_a.my_task",
    max_retries=3,
    bind=True
)
def my_task(self, **kwargs):
    task_id = kwargs.get("task_id")
    request_str = kwargs.get("request")

    request = MyTaskRequest.model_validate_json(request_str)
    queue_data = QueueService.get_task(task_id)

    if queue_data.status != TaskStatusEnum.PENDING:
        return  # idempotency guard

    try:
        queue_data.processing(process_status={"percent": 0, "phase": "start"})

        result = do_work(request)  # your logic here

        queue_data.success(data=result)

    except Exception as e:
        try:
            raise self.retry(exc=e, countdown=5)
        except MaxRetriesExceededError:
            queue_data.kill(detail=str(e))
```

### Step 2 — Add queue name to `.env`
```bash
MY_QUEUE=my-queue-name
```

### Step 3 — Dispatch from `my-app` (`api/queue.py`)
```python
from celery_app import celery_execute

celery_execute.send_task(
    "worker_a.my_task",
    kwargs={"task_id": task_id, "request": request.model_dump_json()},
    queue=settings.MY_QUEUE,
)
```

### Step 4 — Add worker queue to docker-compose
```yaml
# docker/docker-compose-queue.yml
command: [
  "celery", "-A", "main", "worker",
  "-Q", "${MY_QUEUE}",
  "--loglevel=${LOG_LEVEL}",
]
```

---

## 7. Add a new cronjob

### Step 1 — Create task file (`app/cronjobs/my_job/task.py`)
```python
import logging

logger = logging.getLogger(__name__)

def run():
    logger.info("Running my_job...")
    # your logic here
    logger.info("my_job complete")
```

### Step 2 — Register in `app/cronjobs/main.py`
```python
from apscheduler.schedulers.blocking import BlockingScheduler
from my_job.task import run as my_job_run

scheduler = BlockingScheduler()

@scheduler.scheduled_job(trigger='interval', hours=6)
def my_job():
    my_job_run()

scheduler.start()
```

---

## 8. Add a new LLM model to gateway

### Edit `docker_local/config/llm/conf-gateway.yaml`
```yaml
model_list:
  # Existing models...

  # Anthropic Claude
  - model_name: claude-sonnet
    litellm_params:
      model: anthropic/claude-sonnet-4-6
      api_key: "os.environ/ANTHROPIC_API_KEY"

  # AWS Bedrock
  - model_name: bedrock-claude-haiku
    litellm_params:
      model: bedrock/anthropic.claude-haiku-4-5
      aws_access_key_id: "os.environ/AWS_ACCESS_KEY_ID"
      aws_secret_access_key: "os.environ/AWS_SECRET_ACCESS_KEY"
      aws_region_name: "os.environ/AWS_DEFAULT_REGION"
```

### Update `.env`
```bash
CHAT_MODEL=claude-sonnet   # must match model_name above
```

### Rebuild and test
```bash
just start

# Test gateway directly (port 9000)
curl http://localhost:9000/v1/models \
  -H "Authorization: Bearer $AI_GATEWAY_API_KEY"
```

---

## 9. SSE Streaming pattern

Used in `services/search_product/agent_chat.py`. Pattern for new streaming endpoints:

```python
import json
import time
import uuid
from fastapi.responses import StreamingResponse
from typing import AsyncGenerator

def stream_endpoint(request: MyRequest) -> StreamingResponse:
    return StreamingResponse(
        _stream(request),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",   # disable nginx buffering
        }
    )

async def _stream(request: MyRequest) -> AsyncGenerator[str, None]:
    completion_id = f"my-app-{uuid.uuid4().hex[:24]}"
    created = int(time.time())

    # First chunk — role announcement
    yield f"data: {json.dumps({'id': completion_id, 'choices': [{'delta': {'role': 'assistant', 'content': ''}}]})}\n\n"

    async for chunk in upstream_stream(request):
        yield f"data: {json.dumps({'id': completion_id, 'choices': [{'delta': {'content': chunk}}]})}\n\n"

    # Final chunk
    yield f"data: {json.dumps({'id': completion_id, 'choices': [{'delta': {}, 'finish_reason': 'stop'}]})}\n\n"
    yield "data: [DONE]\n\n"
```

---

## 10. Router per ENV pattern

`api/router.py` registers routes conditionally based on `ENV`:

```python
if settings.ENV == Environment.LOCAL:
    # Local: all routes, no auth (for easy dev/testing)
    from api.router_local import router as local_router
    router.include_router(local_router)

elif settings.ENV == Environment.DEV:
    # Dev: real routes + auth
    router.include_router(monitoring.router, prefix="")
    router.include_router(chat.router, prefix="/chat", dependencies=[Depends(get_api_key)])

elif settings.ENV == Environment.STAGING:
    # Staging: same as dev but monitoring hidden from schema
    router.include_router(monitoring.router, prefix="", include_in_schema=False)
    router.include_router(chat.router, prefix="/chat", dependencies=[Depends(get_api_key)])

elif settings.ENV == Environment.PROD:
    # Prod: only essential routes
    router.include_router(monitoring.router, prefix="", include_in_schema=False)
```

**`router_local.py`** — convenience routes for local dev (no auth, extra debug endpoints):
```python
# api/router_local.py
from fastapi import APIRouter
router = APIRouter()

# Include all routes without auth for local testing
router.include_router(monitoring.router, prefix="")
router.include_router(chat.router, prefix="/chat")  # no Depends(get_api_key)
```

---

## 11. Database migrations (Alembic)

Two separate DBs exist — each has its own alembic setup:

| DB | Service | Container | Port (local) |
|---|---|---|---|
| `app-db` | `my-app` | `my-app-local-app-db-1` | 5433 |
| `agent-db` | `agent-server` | `my-app-local-agent-db-1` | 5432 |

### First-time init (per service)
```bash
# From inside app/my-app/ or app/agent-server/
just db-init        # creates alembic/ directory + alembic.ini
```

Edit generated `alembic/env.py` to use `APP_DATABASE_URL` from settings:
```python
from config.env import settings
config.set_main_option("sqlalchemy.url", settings.APP_DATABASE_URL)
```

### Workflow
```bash
# Create migration after changing SQLAlchemy models
just db-migrate message="add users table"

# Apply to running DB
just db-upgrade

# Rollback
just db-downgrade

# View history
just db-history
```

### Via Docker (recommended — runs against containerized DB)
```bash
# Run inside container so it uses docker network DB hostname
docker exec my-app-local-my-app-1 alembic upgrade head
docker exec my-app-local-my-app-1 alembic revision --autogenerate -m "add users"
```

### Startup flow
Migrations run automatically on `just start` via the `app-alembic` / `alembic` containers:
```
app-db healthy → app-alembic (upgrade head, exit) → my-app starts
agent-db healthy → alembic (upgrade head, exit) → agent-server starts
```

---

## 12. Security scans

### Install Trivy (one-time)
```bash
curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh \
  | sh -s -- -b ./bin
```

### Run scans
```bash
just scan-deps      # pip-audit — CVE in Python packages
just scan-code      # bandit — SAST on app/ source
just scan-images    # trivy — HIGH/CRITICAL CVEs in all Docker images
just scan-all       # all three
```

### Included in `just lint`
`bandit` and `pip-audit` run automatically as part of `just lint` (non-blocking, `|| true`).
Run `just scan-deps` or `just scan-code` standalone for strict (blocking) checks.

### Images scanned by `just scan-images`
`my-app`, `my-app-ui`, `agent-server`, `litellm`, `nginx:alpine`, `redis`, `postgres:15`, `rabbitmq:3-management-alpine`

---

**Last Updated:** 2026-04-22
