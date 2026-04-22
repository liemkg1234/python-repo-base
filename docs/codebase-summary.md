# Codebase Summary

**Generated:** 2026-04-22  
**Version:** 1.0.0  
**Project:** Python AI Application Base Template

---

## Quick Overview

This is a production-ready Python AI application base template built with:

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **API Server** | FastAPI | REST endpoints, request validation, async handling |
| **UI Demo** | Streamlit | Interactive interface for testing and demos |
| **Agent Orchestration** | Agno Framework | AI agent with tool use and session management |
| **Tool Interface** | FastMCP | Model Context Protocol server for external APIs |
| **Async Tasks** | Celery + RabbitMQ | Background job processing with retries |
| **Scheduling** | APScheduler | Periodic task execution |
| **Data Layer** | PostgreSQL | Agent sessions, memory, persistent state |
| **Cache/Queue** | Redis | Task results, caching, session storage |
| **Containerization** | Docker Compose | Local dev and remote production deployments |
| **Monitoring** | Grafana Alloy, Langfuse, OpenLit | Logging, tracing, observability |

---

## Directory Structure

```
python-repo-base/
├── app/                                  # All application code
│   ├── my-app/                          # FastAPI backend
│   │   ├── main.py                      # App initialization
│   │   ├── api/                         # API endpoints
│   │   │   ├── router.py                # Route registration hub
│   │   │   ├── monitoring.py            # Health, metrics endpoints
│   │   │   ├── queue.py                 # Task queue endpoints
│   │   │   └── search_product/          # Feature module (example)
│   │   │       ├── chat.py              # Chat endpoint
│   │   │       └── chat_image.py        # Image-based chat
│   │   ├── schemas/                     # Pydantic models
│   │   │   ├── chat.py                  # Chat request/response
│   │   │   ├── chat_image.py            # Image chat models
│   │   │   └── queue.py                 # Queue task models
│   │   ├── services/                    # Business logic
│   │   │   └── search_product/          # Feature services
│   │   ├── config/                      # Configuration
│   │   │   ├── env.py                   # Environment variables (Pydantic Settings)
│   │   │   ├── log.py                   # Logging configuration
│   │   │   ├── sec.py                   # Security & auth
│   │   │   └── tracing.py               # Distributed tracing
│   │   ├── common/                      # Shared utilities
│   │   │   ├── openai.py                # OpenAI client wrapper
│   │   │   ├── detect_language.py       # Language detection
│   │   │   └── agno_client/             # Generated Agno Agent OS client
│   │   ├── celery_app.py                # Celery configuration
│   │   ├── Dockerfile                   # Container image
│   │   └── requirements.txt              # Dependencies (generated)
│   │
│   ├── my-app-ui/                       # Streamlit demo UI
│   │   ├── Chat_Search.py               # Main page
│   │   ├── api/                         # HTTP client to my-app
│   │   ├── .streamlit/                  # Streamlit config
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   ├── agent-server/                    # Agno agent orchestration
│   │   ├── main.py                      # Server bootstrap
│   │   ├── agents/                      # Agent definitions
│   │   │   └── example_agent.py         # Example agent template
│   │   ├── config/                      # Configuration
│   │   │   ├── db.py                    # PostgreSQL connection
│   │   │   ├── llm.py                   # LLM model setup
│   │   │   ├── mcp.py                   # MCP tools registration
│   │   │   ├── tracing.py               # Distributed tracing
│   │   │   └── pricing.json             # Model pricing info
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   ├── mcp/my-service/                  # MCP server (tool interface)
│   │   ├── app.py                       # FastMCP application
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   ├── workers/worker_a/                # Celery worker
│   │   ├── main.py                      # Task definitions
│   │   ├── celery_app.py                # Celery setup
│   │   ├── base/                        # Base classes
│   │   │   ├── schema.py                # Task models
│   │   │   └── service.py               # Queue service
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   │
│   └── cronjobs/                        # Scheduled jobs
│       ├── main.py                      # Scheduler bootstrap
│       ├── collect_keywords_from_gg_trends/
│       │   └── task.py                  # Example cronjob task
│       ├── Dockerfile
│       └── requirements.txt
│
├── docker/                              # Remote deployment compose files
│   ├── docker-compose-app.yml           # App + UI + monitoring
│   ├── docker-compose-agent.yml         # Agent server
│   ├── docker-compose-llm.yml           # LLM gateway
│   ├── docker-compose-mcp.yml           # MCP server
│   ├── docker-compose-nginx.yml         # Nginx reverse proxy
│   ├── docker-compose-queue.yml         # Redis + RabbitMQ
│   └── config/                          # Service configs
│       ├── conf-grafana.alloy           # Monitoring config
│       ├── conf-nginx.conf              # Nginx config
│       └── ...
│
├── docker_local/                        # Local development compose
│   ├── docker-compose-app.yml           # App + UI with hot-reload
│   └── docker-compose-llm.yml           # LLM gateway
│
├── docs/                                # Documentation
│   ├── system-architecture.md           # System design
│   ├── code-standards.md                # Code conventions
│   ├── development-roadmap.md           # Planned features
│   ├── project-changelog.md             # Release history
│   └── codebase-summary.md              # This file
│
├── .claude/                             # Claude Code integration
│   ├── .env.claude.example              # Claude Code environment
│   ├── rules/                           # Project rules & guidelines
│   │   ├── documentation-management.md
│   │   ├── orchestration-protocol.md
│   │   ├── primary-workflow.md
│   │   ├── development-rules.md
│   │   └── team-coordination-rules.md
│   └── skills/                          # Skill definitions
│
├── pyproject.toml                       # Python project config
├── justfile                             # Automation recipes
├── ruff.toml                            # Linting rules
├── .env.example                         # Environment template
├── .env.claude.example                  # Claude environment template
├── Dockerfile                           # Base (if multi-stage)
├── README.md                            # Project overview
└── repomix-output.xml                   # Codebase compaction
```

---

## Core Components

### 1. FastAPI Application (`app/my-app/`)

**Purpose:** REST API backend serving clients and orchestrating services.

**Key Files:**
- `main.py` — App initialization with middleware setup
- `api/router.py` — Central route registration
- `api/monitoring.py` — `/health` and `/metrics` endpoints
- `api/queue.py` — Task queue lifecycle endpoints
- `api/search_product/` — Feature-specific endpoints (example)
- `schemas/` — Pydantic request/response models
- `services/` — Business logic layer
- `config/env.py` — Environment variables (240+ lines)
- `config/log.py` — Structured logging setup
- `config/sec.py` — API key authentication
- `config/tracing.py` — Distributed tracing initialization

**Entry Point:**
```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

**Port:** 8000 (default)

---

### 2. Streamlit UI (`app/my-app-ui/`)

**Purpose:** Interactive web interface for testing and demos.

**Key Files:**
- `Chat_Search.py` — Main Streamlit page
- `api/` — HTTP client abstraction to backend

**Entry Point:**
```bash
streamlit run Chat_Search.py
```

**Port:** 3000 (default via Docker)

---

### 3. Agno Agent Server (`app/agent-server/`)

**Purpose:** AI agent orchestration with tool execution and session management.

**Key Files:**
- `main.py` — FastAPI server with agent endpoints
- `agents/example_agent.py` — Agent definition template (~65 lines)
- `config/db.py` — PostgreSQL connection for agent state
- `config/llm.py` — LLM provider configuration
- `config/mcp.py` — MCP tools registration
- `config/tracing.py` — OpenTelemetry setup

**Agent Capabilities:**
- Tool use via MCP
- Session history management
- User memory persistence
- Function calling interface

**Port:** 8001 (default)

**Example Agent Structure:**
```python
Agent(
    id="example-agent",
    name="Example Agent",
    model=llm,
    instructions="...",
    tools=[mcp_tools],
    db=db,  # PostgreSQL connection
    add_history_to_context=True,
    num_history_runs=5
)
```

---

### 4. MCP Server (`app/mcp/my-service/`)

**Purpose:** Model Context Protocol server exposing tools to agents.

**Key Files:**
- `app.py` (~80 lines) — FastMCP application with tool definitions

**Features:**
- OAuth2 token management
- Async HTTP client with retry logic
- Request/response transformation
- External API wrapping

**Tool Pattern:**
```python
@mcp.tool()
async def search_products(query: str, limit: int = 10) -> list[dict]:
    """Search for products."""
    # Validate, call external API, transform results
    pass
```

---

### 5. Celery Workers (`app/workers/worker_a/`)

**Purpose:** Async task execution with RabbitMQ and Redis.

**Key Files:**
- `main.py` (~100 lines) — Task definitions with retry logic
- `celery_app.py` — Celery configuration
- `base/schema.py` — Task status models
- `base/service.py` — Queue service interface

**Task Status Flow:**
```
PENDING → PROCESSING → SUCCESS (or FAILED/KILLED)
```

**Example Task:**
```python
@celery_execute.task(name="module.task", max_retries=3)
def process_task(self: Task, **kwargs):
    task_id = kwargs.get("task_id")
    request = parse_request(kwargs.get("request"))
    queue_data = QueueService.get_task(task_id)
    
    try:
        queue_data.processing(process_status={...})
        result = do_work(request)
        queue_data.success(data=result)
    except Exception as e:
        # Retry with backoff
        raise self.retry(exc=e, countdown=5)
```

---

### 6. Cronjobs (`app/cronjobs/`)

**Purpose:** Periodic task execution using APScheduler.

**Key Files:**
- `main.py` (~25 lines) — Scheduler setup
- `collect_keywords_from_gg_trends/task.py` — Example job

**Scheduler Pattern:**
```python
@scheduler.scheduled_job(trigger='interval', hours=4)
def scheduled_job():
    logger.info("Running scheduled task...")
    task_execution()
```

---

## Configuration Management

### Environment Variables

**File:** `app/my-app/config/env.py`

**Categories:**
- Application (PROJECT_NAME, ENV, LOG_LEVEL, APP_PORT)
- AI Gateway (AI_GATEWAY_BASE_URL, AI_DEFAULT_PROVIDER, ANTHROPIC_API_KEY)
- Agent Server (AGENT_SERVER_BASE_URL, AGENT_SERVER_API_KEY)
- Queue System (REDIS_URL, RABBITMQ_URL)
- External Services (AWS_*, OpenAI keys)

**Loading:**
1. `.env` file (project root)
2. `.env.docker` (generated by justfile)
3. System environment variables

### Pydantic Settings Pattern

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str
    ENV: Environment = Field(default=Environment.DEV)
    API_KEY: str
    # ... 50+ fields
    
    class Config:
        env_file = ".env"

settings = Settings()
```

---

## Data Persistence

### PostgreSQL
- **Purpose:** Agent sessions, memory, history, user data
- **Client:** psycopg2 (connection pooling)
- **ORM:** SQLAlchemy (via Agno)
- **Location:** `db_name` defined in config

### Redis
- **Purpose:** Cache, task result backend, session storage
- **Client:** redis-py
- **Use Cases:** Rate limiting, temporary data, Celery results
- **Location:** `REDIS_URL` environment variable

### RabbitMQ
- **Purpose:** Celery message broker
- **Client:** celery (via amqp transport)
- **Queues:** Task-based routing
- **Location:** `RABBITMQ_URL` environment variable

---

## Logging Architecture

### Structure

**File:** `app/my-app/config/log.py`

**Handlers:**
- Console: Human-readable (development)
- File: Detailed with line numbers (production audit trail)

**Features:**
- Timezone-aware timestamps (via `TZ_OFFSET`)
- Path filtering (ignore /health, /metrics)
- Environment-specific log files: `{service}-{env}.log`
- Structured format for easy parsing

**Log Levels:**
- DEBUG: Detailed diagnostic info
- INFO: Normal operations
- WARNING: Recoverable issues
- ERROR: Failures requiring attention

---

## Deployment

### Local Development (`docker_local/`)

**Compose Files:**
- `docker-compose-app.yml` — App, UI, workers, cronjobs
- `docker-compose-llm.yml` — LLM gateway

**Services:**
- my-app (8000)
- my-app-ui (3000)
- agent-server (8001)
- mcp (optional)
- worker_a
- cronjobs
- redis
- rabbitmq
- postgres
- llm-gateway

**Volumes:**
- `logs/` — Shared application logs
- `static/public/files/` — Shared file storage

**Start:** `just start-local`

### Remote Deployment (`docker/`)

**Compose Files:**
- `docker-compose-app.yml` — App + UI + monitoring
- `docker-compose-agent.yml` — Agent server
- `docker-compose-mcp.yml` — MCP server
- `docker-compose-queue.yml` — Redis + RabbitMQ
- `docker-compose-nginx.yml` — Reverse proxy
- `docker-compose-llm.yml` — LLM gateway

**Monitoring:**
- Grafana Alloy — Log/metrics collection
- Loki — Log aggregation
- Prometheus — Metrics storage
- Grafana — Visualization

**Deploy:** `just precreate-remote && just start-remote`

---

## Development Workflow

### Setup

```bash
# Initial setup
just environment        # Generate .env
just setup             # Create venv, install deps

# Or with existing env
just install-hooks     # Install pre-commit hooks
```

### Code Quality

```bash
just fmt               # Format + isort
just lint              # Check for issues
```

### Local Development

```bash
just start-local       # Start all services
just stop-local        # Stop all services

# Or use Claude Code
just vibe              # Launch claude interactive development
```

### Testing

```bash
pytest app/my-app/tests/
```

---

## Dependencies

### Core

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | ≥0.104.0 | Web framework |
| pydantic | ≥2.4.2 | Data validation |
| uvicorn | ≥0.23.2 | ASGI server |
| agno | 2.1.5 | Agent orchestration |
| celery | ≥5.5.3 | Task queue |
| redis | ≥6.2.0 | Cache & results |
| psycopg2 | ≥2.9.11 | PostgreSQL driver |
| openai | ≥1.99.9 | LLM provider |
| langfuse | ≥3.3.4 | LLM tracing |
| streamlit | ≥1.14.1 | UI framework |
| fastmcp | 2.13.0.2 | MCP server |
| apscheduler | (implied) | Job scheduling |

### Development

- pytest, mypy, ruff, isort, pre-commit

---

## Error Handling

### API Layer
- Pydantic validation errors → 422 response
- Business logic errors → 400/500 HTTPException
- Logging with context

### Worker Layer
- Automatic retry with exponential backoff
- Task status tracking (PENDING/PROCESSING/SUCCESS/FAILED)
- Error details stored with task

### Agent Layer
- Tool call retries (configurable limit)
- Graceful degradation on tool failure
- Session persistence across restarts

---

## Security

### Implemented
- ✅ No hardcoded secrets (environment variables)
- ✅ Input validation (Pydantic)
- ✅ CORS configurable
- ✅ API key validation
- ✅ Logging excludes sensitive data

### Recommended for Production
- Implement JWT/OAuth2 authentication
- Add rate limiting
- Use secrets manager (Vault/AWS Secrets Manager)
- Audit logs for PII leakage
- Encrypt sensitive data in transit and at rest

---

## Key Statistics

| Metric | Value |
|--------|-------|
| Total Python Modules | 50+ |
| Main Application LOC | 200-500 per module |
| Total Dependency Groups | 5 (my-app, my-app-ui, agent-server, mcp, dev) |
| Docker Services | 8+ |
| Configuration Variables | 50+ |
| API Endpoints | 5+ (extensible) |
| Example Tasks | 1 (weather) |
| Example Cronjobs | 1 (keywords) |

---

## Extension Points

### Adding a New Feature

1. **Create endpoint:** `app/my-app/api/my-feature.py`
2. **Add models:** `app/my-app/schemas/my_feature.py`
3. **Add service:** `app/my-app/services/my_feature/service.py`
4. **Register route:** Include in `api/router.py`
5. **Update env.py:** Add new configuration if needed
6. **Test:** `pytest app/my-app/tests/test_my_feature.py`

### Adding a New Agent

1. **Create agent:** `app/agent-server/agents/my_agent.py`
2. **Define tools:** Reference in agent's `mcp.include([...])`
3. **Add instructions:** Custom system prompt
4. **Register:** Add to agent registry

### Adding a New MCP Tool

1. **Define tool:** `@mcp.tool()` decorator in `app/mcp/my-service/app.py`
2. **Implement:** Async function with docstring
3. **Transform response:** Format for agent consumption
4. **Register:** Referenced in agent server config

### Adding a New Worker Task

1. **Define task:** `@celery_execute.task()` decorator in `app/workers/worker_a/main.py`
2. **Implement:** Task logic with status updates
3. **Add retry logic:** `self.retry(exc=e, countdown=5)`
4. **Handle errors:** Store error details on failure

### Adding a New Cronjob

1. **Create task:** `app/cronjobs/my_job/task.py`
2. **Register:** `@scheduler.scheduled_job(trigger='interval', hours=X)`
3. **Implement:** Job logic
4. **Test:** Manual invocation before scheduling

---

## Testing Strategy

### Unit Tests
- Test individual functions/methods
- Mock external dependencies
- Location: `app/*/tests/`

### Integration Tests
- Test API endpoints
- Use `TestClient` from FastAPI
- Test with real database (or test DB)

### Load Tests
- Measure API latency under concurrent requests
- Tools: locust, k6, or Apache JMeter

### System Tests
- Full Docker Compose setup
- Test inter-service communication
- Verify health checks

---

## Monitoring & Observability

### Logging
- Application logs → File + Console
- Aggregated via Grafana Alloy
- Searchable in Loki

### Tracing
- LLM calls traced in Langfuse
- Agent execution tracked with costs
- OpenLit provides OpenTelemetry integration

### Metrics
- Application metrics (requests, latency)
- Infrastructure metrics (CPU, memory, disk)
- Collected by Grafana Alloy

### Health Checks
- `/health` endpoint in FastAPI
- Database connectivity checks
- Service dependency verification

---

## Performance Considerations

### Optimization Strategies
- Async/await for I/O-bound operations
- Connection pooling (DB, HTTP)
- Caching in Redis for hot data
- Database indexing on frequently queried columns
- Pagination for large result sets

### Scaling
- **Horizontal:** Add more FastAPI/Worker instances behind load balancer
- **Vertical:** Increase instance resources (CPU, RAM)
- **Database:** Read replicas, connection pooling
- **Cache:** Redis cluster, cache invalidation strategy

---

## Maintenance

### Regular Tasks
- Monitor logs for errors
- Review and optimize slow queries
- Update dependencies (security patches)
- Backup database daily
- Rotate secrets quarterly

### Troubleshooting
- Check application logs: `app/logs/`
- Monitor Docker: `docker logs service-name`
- Test health endpoint: `curl http://localhost:8000/health`
- Verify connectivity: `redis-cli ping`, `psql -U postgres -d postgres`

---

## Related Documentation

- `system-architecture.md` — Detailed system design
- `code-standards.md` — Code conventions and patterns
- `development-roadmap.md` — Planned features
- `project-changelog.md` — Release history
- `README.md` — Quick start guide
