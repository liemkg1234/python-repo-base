# Project Overview & Product Development Requirements

## Project Identity

**Name:** ebayjp-chat-ai (Python Repo Base)  
**Purpose:** AI-powered product search assistant using eBay data, built as a production-ready Python monorepo template.  
**Status:** Active Development (Phase 1-2)  
**Team:** Solo/Small team  
**Repository:** BlueDragonVietnam/python-repo-base

---

## Vision & Goals

### Primary Vision
Provide a reusable, production-ready foundation for Python AI applications that combines:
- Multi-service architecture (monorepo pattern)
- Enterprise-grade AI agent capabilities (Agno framework)
- Scalable async task processing (Celery + RabbitMQ)
- Comprehensive observability (Langfuse + Grafana)
- Simple local-to-remote deployment (Docker Compose)

### Core Goals

| Goal | Success Criteria |
|------|-----------------|
| **Reduce AI app bootstrap time** | Template → working app in <2 hours |
| **Multi-environment support** | LOCAL/DEV/STAGING/PROD routing built-in |
| **Production-ready from day 1** | Auth, logging, tracing, monitoring included |
| **Scalable architecture** | Stateless services, horizontal scaling enabled |
| **Clear patterns** | Developers can add features following established conventions |

---

## Feature Set

### Tier 1: Core Features (IMPLEMENTED)

**FastAPI Application (`my-app`)**
- RESTful chat endpoints with Pydantic validation
- Optional image URL support (validated via S3)
- Streaming SSE response format (OpenAI-compatible)
- Environment-conditional route registration
- Structured logging with timezone support
- API key authentication

**AI Agent Layer (`agent-server`)**
- Agno AgentOS framework with multiple agent registry
- PostgreSQL session/memory persistence
- Tool execution via MCP (Model Context Protocol)
- Langfuse + OpenLit distributed tracing
- Toon format result encoding for compact LLM input

**Queue System (`worker_a` + Celery)**
- RabbitMQ message broker
- Redis result backend + caching
- Task status state machine (PENDING → PROCESSING → SUCCESS/FAILED)
- Automatic retry with exponential backoff
- Progress tracking and timeout handling

**Scheduled Jobs (`cronjobs`)**
- APScheduler integration
- Collect keywords from Google Trends (4hr interval, example)
- Independent container deployment
- Shared logging infrastructure

**UI Demo (`my-app-ui`)**
- Streamlit chat interface
- Real-time response streaming
- Search product functionality
- API client abstraction

### Tier 2: Infrastructure (IMPLEMENTED)

**Local Development**
- docker-compose with hot-reload volumes
- Single-command startup (`just start`)
- PostgreSQL + Redis + RabbitMQ included
- LLM gateway service

**Remote Deployment**
- Multi-compose file architecture (app, agent, mcp, queue, nginx, llm)
- Grafana Alloy monitoring stack
- Nginx reverse proxy
- Service orchestration ready

**Configuration**
- Pydantic Settings (environment-driven)
- ENV-based service selection (LOCAL/DEV/STAGING/PROD)
- Secrets via environment variables

### Tier 3: Observability (IMPLEMENTED)

**Logging**
- Structured, timezone-aware logging
- Console (dev) + file handlers
- Service-specific log filenames

**Tracing**
- Langfuse integration for LLM calls
- OpenInference + OpenLit instrumentation
- Grafana Alloy log/metrics collection

**Monitoring**
- Health check endpoints (`/health`)
- Prometheus metrics exposure
- Docker container health checks

---

## User Flows

### Flow 1: Chat with Search Product (Direct LLM)

```
User Query
  ↓
POST /chat/search-product
  ↓
[Validation: image URLs, schema]
  ↓
ChatSearchProductService
  ↓
Build messages, call OpenAI gateway
  ↓
Stream SSE response
  ↓
Client receives chat completion
```

### Flow 2: Chat with Agent

```
User Query + Session ID
  ↓
POST /chat/search-product (agent mode)
  ↓
AgentChatSearchProductService
  ↓
Call agent-server API (HTTP)
  ↓
Agent evaluates query, decides tool use
  ↓
Agent calls MCP tools (eBay search, product info)
  ↓
Process results, store in PostgreSQL session
  ↓
Return response to FastAPI
  ↓
Stream SSE to client
```

### Flow 3: Async Task Submission

```
Client submits task (GET /queue/{task_id})
  ↓
Create QueueRes (PENDING)
  ↓
Send Celery task to RabbitMQ
  ↓
Return task_id to client
  ↓
Worker picks up task
  ↓
Update status: PENDING → PROCESSING
  ↓
Execute business logic
  ↓
On success: Save result → SUCCESS
  ↓
On error: Retry or FAILED
  ↓
Client polls /queue/{task_id} to check status
```

---

## Technical Architecture

**Language:** Python 3.12  
**Dependency Manager:** uv + pyproject.toml (dependency groups)  
**Code Quality:** Ruff (line length: 120), isort, pytest

### Key Libraries

| Component | Library | Version |
|-----------|---------|---------|
| Web Framework | FastAPI | ≥0.104.0 |
| AI Agent | Agno | 2.1.5 |
| MCP Server | FastMCP | 2.13.0.2 |
| Task Queue | Celery | ≥5.5.3 |
| Message Broker | RabbitMQ | Latest |
| Cache/Backend | Redis | ≥6.2.0 |
| Database | PostgreSQL | Latest |
| Tracing | Langfuse | ≥3.3.4 |
| UI | Streamlit | ≥1.14.1 |
| Cloud Storage | boto3 (AWS S3) | ≥1.40.18 |

---

## Deployment Patterns

### Local Development
```bash
ENV=local just start
```
- Single docker-compose file
- Hot-reload for source code
- Full observability stack
- All 9 services in one deploy

### Remote (DEV/STAGING/PROD)
```bash
ENV=dev just start
```
- Multi-compose files (app, agent, mcp, queue, llm, nginx)
- Separate PostgreSQL for agent
- Nginx reverse proxy
- Production-grade configuration

---

## Known Limitations & Planned Features

### Current Limitations

1. **Commented-out Features in `services/search_product/chat.py`:**
   - Query encoding (product matching not yet implemented)
   - Product filtering pipeline
   - Price normalization

2. **Template Example Workers:**
   - `worker_a/main.py` contains WeatherRequest (template example)
   - Real production workers follow this pattern

3. **MCP Server Auto-Generation:**
   - Tools dynamically generated from external OpenAPI specs
   - Generated `common/agno_client/` should not be manually edited

### Planned (Roadmap)

- [ ] Advanced auth (JWT / OAuth2 per user)
- [ ] Vector database integration (RAG support)
- [ ] Multi-agent coordination (agent-to-agent messaging)
- [ ] WebSocket real-time updates
- [ ] API rate limiting (Redis-backed)
- [ ] GraphQL alternative to REST
- [ ] Advanced monitoring dashboard

---

## Dependencies & Constraints

### External Services

- **LLM Provider:** OpenAI-compatible gateway (configurable)
- **AWS S3:** File storage + image hosting
- **Langfuse:** LLM call tracing
- **PostgreSQL:** Agent session/memory persistence
- **RabbitMQ + Redis:** Queue infrastructure

### Environment Assumptions

- Docker 20.10+ and Docker Compose 2.0+
- Python 3.12 (enforced via pyproject.toml)
- Sufficient disk space for PostgreSQL + log volumes
- Open ports: 8000 (app), 3000 (UI), 8001 (agent), 15672 (RabbitMQ), 6379 (Redis)

### Breaking Changes / Migration Paths

None documented yet (v0.1.0 is initial release).

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Time to first working app | < 2 hours |
| Test coverage | > 70% |
| API response time (p95) | < 2 seconds |
| Agent response latency | < 5 seconds |
| Error rate | < 0.1% |
| Uptime (monitoring enabled) | > 99.5% |

---

## Compliance & Security

### Security Checklist

- [x] API key authentication (`config/sec.py`)
- [x] CORS policy enforcement (FastAPI middleware)
- [x] Secrets via environment variables (never in code)
- [x] Log sanitization (sensitive fields excluded)
- [x] S3 image validation (size + content-type)
- [ ] Rate limiting (future)
- [ ] User authentication (future)

### Data Handling

- **User queries:** Stored in PostgreSQL agent sessions (if agent mode enabled)
- **Tracing data:** Sent to Langfuse (external)
- **Images:** Validated via S3, not stored locally
- **Logs:** Written to shared volume (10GB default)

---

## Document Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-04-22 | Initial PDR, Tier 1-3 features documented |

---

## Next Steps

1. **Developers:** Read `code-standards.md` for coding conventions
2. **Architects:** Review `system-architecture.md` for service interactions
3. **DevOps:** Follow `deployment-guide.md` for Docker setup
4. **Feature Owners:** Check `development-roadmap.md` for phasing
5. **Contributors:** Fork template, rename `my-app`, start building
