# System Architecture

## Overview

This is a production-ready Python AI application base template with a modular architecture supporting multiple deployment patterns. The system separates concerns into independent microservices that communicate via well-defined interfaces.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Layer                            │
├────────────────────────┬────────────────────────┬────────────────┤
│   Web UI (Streamlit)   │    Mobile/Web Client   │    MCP Clients │
│  (my-app-ui:3000)      │    (HTTP REST API)     │                │
└───────────┬────────────┴───────┬────────────────┴────────────────┘
            │                    │
            │  HTTP/WebSocket    │  HTTP/REST
┌───────────▼────────────────────▼──────────────────────────────────┐
│                      API Gateway / Reverse Proxy (Nginx)          │
│                         (Remote deployment only)                  │
└───────────┬────────────────────┬──────────────────────────────────┘
            │                    │
┌───────────▼──────────┐  ┌──────▼────────────────────────────────────┐
│   FastAPI App        │  │      Agno Agent Server                    │
│  (my-app:8000)       │  │   (agent-server:8001)                     │
│                      │  │                                            │
│ • Chat endpoints     │  │ • Agent orchestration                     │
│ • Search API         │  │ • Tool execution                          │
│ • Queue mgmt         │  │ • Session/memory management              │
└───────┬──────────────┘  └──────┬─────────────────────────────────────┘
        │                        │
        │ Redis connection       │ PostgreSQL connection
        │                        │
        ├────────────────────────┼──────────────────┐
        │                        │                  │
┌───────▼────────────────────────▼──────┐  ┌──────▼──────────────────┐
│    Cache & Queue System               │  │   Data Persistence      │
│                                       │  │                          │
│ • Redis (cache, result backend)       │  │ • PostgreSQL database   │
│ • RabbitMQ (message broker)           │  │   - Agent memory/state  │
│                                       │  │   - Session data        │
└───────┬────────────────────────────┬──┘  │   - User data           │
        │                            │     └──────────────────────────┘
        │                            │
┌───────▼────────────────────────┬──▼───────────────────────────────────┐
│      Celery Workers            │    Scheduled Jobs (APScheduler)      │
│   (worker_a:port)              │        (cronjobs:no-port)            │
│                                │                                      │
│ • Async task execution         │ • Periodic data collection           │
│ • Long-running jobs            │ • Maintenance tasks                  │
│ • Failure handling & retry     │ • Index updates                      │
└────────────────────────────────┴──────────────────────────────────────┘
        │
┌───────▼──────────────────────────────────────────────────────────────┐
│              External Services & LLM Providers                       │
│                                                                       │
│ • OpenAI API / AI Gateway                                            │
│ • Third-party APIs (MCP tools)                                       │
│ • Monitoring: Langfuse, OpenLit                                      │
└───────────────────────────────────────────────────────────────────────┘

        ┌──────────────────────────────────────┐
        │   MCP Server (my-service)            │
        │                                      │
        │ • FastMCP framework                  │
        │ • Tool interface for agents          │
        │ • External API wrapper               │
        └──────────────────────────────────────┘
```

## Core Components

### 1. FastAPI Application (`app/my-app/`)

**Purpose:** Main API server and business logic orchestration.

**Key Features:**
- RESTful endpoints for client interactions
- WebSocket support for real-time streaming
- Request/response validation via Pydantic schemas
- CORS-enabled for cross-origin requests
- Structured logging with timezone support

**Key Files:**
- `main.py` — FastAPI app initialization, middleware setup
- `api/router.py` — Route registration
- `api/search_product/chat.py` — Chat and search endpoints
- `api/queue.py` — Queue task management
- `schemas/` — Request/response models
- `services/` — Business logic layer
- `config/env.py` — Environment variables (Pydantic Settings)
- `config/log.py` — Logging configuration

**Communication:**
- HTTP/REST ↔ Clients
- HTTP ↔ Agent Server (agent calls)
- Celery ↔ Redis (task queueing)

---

### 2. Streamlit UI (`app/my-app-ui/`)

**Purpose:** Demo UI for testing and internal tooling.

**Features:**
- Real-time chat interface
- Search product functionality
- Streaming response handling
- API client abstraction

**Key Files:**
- `Chat_Search.py` — Main Streamlit page
- `api/` — HTTP client to my-app

---

### 3. Agno Agent Server (`app/agent-server/`)

**Purpose:** AI agent orchestration with tool use and memory management.

**Key Capabilities:**
- Multi-agent support with agent registry
- Tool execution via MCP
- Session and conversation history management
- User memory persistence
- Function calling interface

**Key Files:**
- `main.py` — Server bootstrap
- `agents/example_agent.py` — Agent definition template
- `config/llm.py` — LLM provider configuration
- `config/mcp.py` — MCP tools registration
- `config/db.py` — PostgreSQL connection for agent state
- `config/tracing.py` — Distributed tracing setup

**Communication:**
- HTTP ← FastAPI app (agent calls)
- PostgreSQL ← Session/memory storage
- HTTP → LLM Provider / AI Gateway
- MCP → Tool execution

---

### 4. MCP Server (`app/mcp/my-service/`)

**Purpose:** Model Context Protocol server providing tool interface for agents.

**Features:**
- Tool exposure via standard MCP interface
- OAuth2 token management for external APIs
- Async HTTP client with retry logic
- Request/response transformation

**Key Files:**
- `app.py` — FastMCP application and tool definitions

**Communication:**
- MCP Interface ← Agent Server (tool calls)
- HTTP ↔ External Services (API calls)

---

### 5. Celery Workers (`app/workers/worker_a/`)

**Purpose:** Async task execution and background job processing.

**Capabilities:**
- Task queuing via RabbitMQ
- Result storage in Redis
- Automatic retry with exponential backoff
- Progress tracking
- Error handling and failure notifications

**Key Files:**
- `main.py` — Task definitions
- `celery_app.py` — Celery configuration
- `base/schema.py` — Task status models
- `base/service.py` — Queue service interface

**Task Flow:**
```
Client → FastAPI /queue endpoint
    ↓
Create task record (PENDING)
    ↓
Send Celery task to RabbitMQ
    ↓
Worker picks up task
    ↓
Update status → PROCESSING
    ↓
Execute task logic
    ↓
Update status → SUCCESS or FAILED
    ↓
Store result in Redis/PostgreSQL
    ↓
Client polls or receives webhook notification
```

---

### 6. Scheduled Jobs (`app/cronjobs/`)

**Purpose:** Periodic task execution and maintenance jobs.

**Features:**
- APScheduler for task scheduling
- Configurable intervals (hourly, daily, weekly, etc.)
- Independent container deployment
- Logging to shared volume

**Key Files:**
- `main.py` — Scheduler configuration
- `collect_keywords_from_gg_trends/task.py` — Job task

---

## Data Flow

### Request → Response Flow (Synchronous)

```
Client HTTP Request
    ↓
FastAPI Router → Endpoint Handler
    ↓
Schema Validation (Pydantic)
    ↓
Service Layer (Business Logic)
    ↓
Agent Server Call (if needed)
    ↓
Agent executes tools (MCP)
    ↓
Response formatting
    ↓
HTTP Response ← Client
```

### Task Queue Flow (Asynchronous)

```
Client submits task (/queue endpoint)
    ↓
Create QueueTask record (PENDING)
    ↓
Send Celery task to RabbitMQ
    ↓
ACK to client with task_id
    ↓
Worker receives task
    ↓
Update status: PENDING → PROCESSING
    ↓
Execute task (with progress updates)
    ↓
On success: Save result → SUCCESS
    ↓
On error: Retry or move to FAILED
    ↓
Client polls /queue/{task_id} for status
    ↓
When complete, client downloads result
```

### Agent Execution Flow

```
FastAPI endpoint receives user query
    ↓
Call Agent Server API
    ↓
Agent processes message
    ↓
Agent decides if tool use needed
    ↓
Agent calls MCP Server for tools
    ↓
MCP Server transforms requests to external APIs
    ↓
Process results
    ↓
Generate response
    ↓
Store in agent session/memory (PostgreSQL)
    ↓
Return to FastAPI ← Client
```

---

## Infrastructure

### Local Development (`docker_local/`)

**Deployment:** `docker-compose`

**Services:**
- `my-app` — FastAPI backend (host port: 8000)
- `my-app-ui` — Streamlit UI (host port: 3000)
- `agent-server` — Agno agent server (host port: 8001)
- `mcp` — MCP server
- `worker_a` — Celery worker
- `cronjobs` — APScheduler jobs
- `redis` — Cache and task result backend
- `rabbitmq` — Message broker
- `postgres` — Agent session/memory store
- `llm-gateway` — OpenAI-compatible LLM endpoint

**Volumes:**
- `logs/` — Shared application logs
- `static/public/files/` — Shared file storage

---

### Remote Deployment (`docker/`)

**Deployment:** Docker Swarm or Kubernetes (via compose files)

**Compose Files:**
- `docker-compose-app.yml` — App + UI + Monitoring
- `docker-compose-agent.yml` — Agent server
- `docker-compose-mcp.yml` — MCP server + gateway
- `docker-compose-queue.yml` — Redis + RabbitMQ
- `docker-compose-nginx.yml` — Nginx reverse proxy
- `docker-compose-llm.yml` — LLM gateway

**Monitoring Stack:**
- Grafana Alloy — Log/metrics collection
- Loki — Log aggregation
- Prometheus — Metrics storage
- Grafana — Visualization

---

## Configuration Management

### Environment Variables

All configuration is externalized via environment variables (Pydantic Settings):

**File:** `app/my-app/config/env.py`

**Categories:**
- **Application:** `PROJECT_NAME`, `ENV`, `LOG_LEVEL`, `APP_PORT`
- **AI Provider:** `AI_GATEWAY_BASE_URL`, `AI_DEFAULT_PROVIDER`, `ANTHROPIC_API_KEY`
- **Agent Server:** `AGENT_SERVER_BASE_URL`, `AGENT_SERVER_API_KEY`, `EXAMPLE_AGENT_ID`
- **Queue System:** `REDIS_URL`, `RABBITMQ_URL`
- **External Services:** `AWS_*`, OpenAI keys

**Loading Order:**
1. `.env` (project root)
2. `.env.docker` (generated by Justfile)
3. System environment variables

---

## Error Handling & Resilience

### API Layer
- **Pydantic validation:** Automatic request validation with detailed errors
- **HTTP exception handling:** Structured error responses
- **Logging:** All errors logged with context

### Worker Layer
- **Automatic retry:** Exponential backoff (configurable max retries)
- **Task status tracking:** PENDING → PROCESSING → SUCCESS/FAILED
- **Error details saved:** Worker exceptions stored with task records

### Agent Layer
- **Tool call retries:** Configurable retry limits
- **Graceful degradation:** Agent can recover from tool failures
- **Session persistence:** Conversation history survives restarts

### Queue System
- **Message broker:** RabbitMQ ensures message delivery
- **Result backend:** Redis ensures task results are persisted
- **Health checks:** Docker containers auto-restart on failure

---

## Logging & Observability

### Logging Architecture

**Pattern:** Structured, timezone-aware, multi-handler logging

**File:** `app/my-app/config/log.py`

**Handlers:**
- **Console:** Human-readable format (development)
- **File:** Detailed format with line numbers (production audit trail)

**Features:**
- Custom timezone formatter (`TZ_OFFSET` env var)
- Path filtering (e.g., exclude `/health` checks)
- Environment-specific filenames: `{service}-{env}.log`

### Distributed Tracing

**Tools:**
- **Langfuse:** LLM call tracing and analytics
- **OpenLit:** OpenTelemetry-based instrumentation
- **Grafana Alloy:** Log and metrics collection

---

## Security Considerations

### Authentication & Authorization

- **API Key Auth:** Custom header validation in `config/sec.py`
- **CORS Policy:** Configurable via FastAPI middleware
- **MCP Token Management:** OAuth2 token refresh in MCP server

### Data Protection

- **Secrets Management:** Via environment variables (never in code)
- **Password Storage:** Agent credentials in secure PostgreSQL storage
- **Log Sanitization:** Sensitive fields excluded from logs

---

## Scaling & Performance

### Horizontal Scaling

- **FastAPI:** Stateless, scales via multiple instances behind load balancer
- **Workers:** Scale by increasing worker count; RabbitMQ distributes tasks
- **Agent Server:** Stateless for horizontal scaling; session state in PostgreSQL

### Caching Strategy

- **Redis:** Response caching, session state, rate limiting
- **Query optimization:** Agent session queries indexed in PostgreSQL

### Connection Pooling

- **Database:** psycopg2 with connection pool
- **HTTP:** httpx with connection pooling in MCP server

---

## Deployment Checklist

1. **Environment Configuration:** Set `.env` with production secrets
2. **Database Migration:** Initialize PostgreSQL schema
3. **Docker Build:** `just precreate-remote` (remote) or local compose up
4. **Health Checks:** Verify all services respond to health endpoints
5. **Monitoring:** Confirm Grafana Alloy collection is active
6. **Smoke Tests:** Send test requests to `/health` and sample endpoints
7. **Log Inspection:** Check container logs for startup errors

---

## Future Extension Points

- **Multi-agent coordination:** Add agent-to-agent communication
- **Vector database:** Integrate for semantic search/RAG
- **Advanced auth:** Implement JWT or OAuth2 for users
- **API rate limiting:** Add Redis-backed rate limiter
- **GraphQL:** Alternative to REST for complex queries
- **WebSocket streaming:** Real-time updates to clients
