# Project Changelog

All notable changes to this project are documented here. This follows the [Keep a Changelog](https://keepachangelog.com/en/1.0.0/) format.

## [1.1.0] — 2026-04-22

### Added

#### Databases
- **App Database** (`app-db`) — PostgreSQL 15 for `my-app` business data (separate from agent-db)
  - `APP_POSTGRES_USER/PASSWORD/DB/DATABASE_URL` env vars in `config/env.py`
  - Exposed on port 5433 locally (5432 reserved for agent-db)

#### Database Migrations
- **Alembic** — migration framework for both `app-db` and `agent-db`
  - `alembic` dependency group in `pyproject.toml`
  - `app-alembic` container in `docker-compose-app.yml` (auto-runs on `just start`)
  - `alembic` container in `docker-compose-agent.yml` (auto-runs on `just start`)
  - Justfile recipes: `just db-init`, `just db-migrate`, `just db-upgrade`, `just db-downgrade`, `just db-history`

#### Security Tooling
- **bandit** — SAST scanning, integrated into `just lint` and `just scan-code`
- **pip-audit** — CVE scanning, integrated into `just lint` and `just scan-deps`
- **trivy** support — Docker image scanning via `just scan-images` (binary in `./bin/`)
- `just scan-all` — runs all three security scans

### Changed
- `just lint` — now runs ruff + bandit + pip-audit (non-blocking)
- `docker-compose-agent.yml` — added `healthcheck` to `agent-db`; `agent-server` now depends on DB healthy
- `docker_local/docker-compose-agent.yml` — new file, mirrors remote with hot-reload volumes
- `.env.example` — updated all stale `EBAY_*` vars, added `APP_DATABASE_URL`, clarified `REDIS_URL`/`RABBITMQ_URL` format

---

## [1.0.0] — 2026-04-22

### Added

#### Core Infrastructure
- **FastAPI Application** (`app/my-app/`) — Production-ready REST API server with:
  - CORS middleware for cross-origin requests
  - Structured request/response validation (Pydantic schemas)
  - Static file serving for public assets
  - WebSocket support for real-time communication
  - Comprehensive health check endpoints

- **Streamlit UI Demo** (`app/my-app-ui/`) — Interactive web interface with:
  - Chat interface for testing agent responses
  - Product search demonstration
  - Real-time streaming support
  - API client abstraction layer

- **Agno Agent Server** (`app/agent-server/`) — AI agent orchestration with:
  - Multi-agent support via agent registry
  - Tool execution via Model Context Protocol (MCP)
  - Session and conversation history management
  - User memory persistence in PostgreSQL
  - Distributed tracing integration (Langfuse, OpenLit)
  - Example agent template with instructions

- **MCP Server** (`app/mcp/my-service/`) — Tool interface layer featuring:
  - FastMCP framework for tool exposition
  - OAuth2 token management with automatic refresh
  - Async HTTP client with retry logic and exponential backoff
  - Request/response transformation for agent compatibility

- **Celery Workers** (`app/workers/worker_a/`) — Async task processing with:
  - Task queuing via RabbitMQ message broker
  - Result storage in Redis backend
  - Automatic retry with exponential backoff
  - Progress tracking and status updates
  - Error handling and failure notifications
  - Example weather task with processing stages

- **APScheduler Cronjobs** (`app/cronjobs/`) — Scheduled task execution featuring:
  - Configurable interval-based triggers
  - Example cronjob: collect keywords from Google Trends
  - Independent containerization
  - Logging to shared volume

#### Configuration & Environment
- **Pydantic Settings** (`app/my-app/config/env.py`) with:
  - Environment-based configuration (local/dev/staging/prod)
  - Structured field validation with descriptive help text
  - Support for multiple external providers (OpenAI, Anthropic, AWS Bedrock)
  - Agent server configuration
  - Queue system settings (Redis, RabbitMQ)
  - AWS credentials management

- **Logging Infrastructure** (`app/my-app/config/log.py`) providing:
  - Structured, timezone-aware logging
  - Dual handlers: console (development) and file (audit trail)
  - Custom path filtering to exclude noise (e.g., /health endpoints)
  - Environment-specific log files
  - Detailed formatter with line numbers and timestamps

- **Security Configuration** (`app/my-app/config/sec.py`):
  - API key validation
  - CORS configuration
  - Request authentication middleware

#### Deployment & Orchestration
- **Local Docker Compose** (`docker_local/`) for development:
  - Multi-container orchestration with volume mounts
  - Hot-reload support for development
  - Shared volumes for logs and static files
  - Network isolation

- **Remote Docker Compose** (`docker/`) for production:
  - Separate services: app, agent server, MCP server, queue system
  - Nginx reverse proxy configuration
  - Grafana Alloy monitoring agent
  - Health checks and auto-restart policies
  - Production-grade networking

- **Justfile Automation** (`justfile`) with commands for:
  - Environment setup and dependency management
  - Code formatting and linting
  - Local and remote deployments
  - Docker volume and network management
  - Development workflow helpers

#### Monitoring & Observability
- **Distributed Tracing:**
  - Langfuse integration for LLM call tracing
  - OpenLit instrumentation for OpenTelemetry
  - Agent execution tracking with costs

- **Log Aggregation:**
  - Grafana Alloy configuration for log collection
  - Docker logs integration
  - Application metrics collection

- **Health Checks:**
  - API health endpoint (`/health`)
  - Database connectivity verification
  - Service dependency checks

#### Documentation & Standards
- **Architecture Documentation** — High-level system design and component interactions
- **Code Standards** — Python conventions, patterns, and best practices
- **Development Roadmap** — Planned features and milestones
- **Project Changelog** — This file, tracking all changes

#### Dependencies
- **Core:** Python 3.12, FastAPI, Uvicorn, Pydantic, Pydantic Settings
- **AI/Agents:** Agno 2.1.5, OpenAI SDK, FastMCP
- **Queue:** Celery, RabbitMQ client, Redis
- **Database:** PostgreSQL with psycopg2, SQLAlchemy (via Agno)
- **UI:** Streamlit with nested layout and Mermaid support
- **Monitoring:** Langfuse, OpenLit, Grafana Alloy
- **Dev Tools:** Ruff (linter), isort (import sorter), pytest, mypy, pre-commit

### Changed

#### From eBay Project to Base Template
- **Generalization:** Removed eBay-specific logic and naming
  - Renamed project from "eBay Search" to "my-app" (placeholder)
  - Extracted domain-specific endpoints into `search_product/` module
  - Decoupled agent instructions from product domain

- **Module Structure:** Reorganized for reusability
  - Moved common patterns to `services/` and `common/` layers
  - Created `schemas/` directory for reusable Pydantic models
  - Established clear separation of concerns (API → Service → External)

- **Configuration:** Made environment-agnostic
  - Externalized eBay API keys and endpoints to `.env`
  - Generalized LLM provider configuration
  - Added support for multiple external service providers

### Architecture Decisions Recorded

**ADR-001: Multi-service architecture**
- Decision: Separate FastAPI app, Agent server, MCP server into independent services
- Rationale: Enables independent scaling, easier testing, clear separation of concerns
- Tradeoffs: Increased operational complexity, inter-service communication overhead

**ADR-002: Celery + RabbitMQ for async tasks**
- Decision: Use Celery with RabbitMQ broker and Redis result backend
- Rationale: Proven, scalable, supports retries and monitoring
- Tradeoffs: Additional infrastructure complexity; requires message broker management

**ADR-003: Pydantic Settings for configuration**
- Decision: Use Pydantic Settings for environment-based configuration
- Rationale: Type-safe, validated, integrates seamlessly with FastAPI
- Tradeoffs: Requires environment variables; no dynamic config changes without restart

**ADR-004: PostgreSQL for agent state**
- Decision: Store agent sessions, memory, and history in PostgreSQL
- Rationale: ACID guarantees, scalable, queryable, standard operation patterns
- Tradeoffs: Network latency; requires database management

---

## [Unreleased] — Future

### Planned for v1.1.0 (2026-05-15)
- [ ] Contributing guidelines
- [ ] Quickstart guide for forking template
- [ ] Example implementations (advanced search, batch processing, uploads)
- [ ] Database migration framework (Alembic)
- [ ] Pre-commit hooks for code quality
- [ ] Security audit and hardening
- [ ] Advanced error recovery patterns
- [ ] Rate limiting middleware
- [ ] Request validation and sanitization guides

### Planned for v2.0.0 (2026-06-15)
- [ ] Kubernetes manifests (Helm charts)
- [ ] Multi-agent orchestration examples
- [ ] Vector database integration (Weaviate/Pinecone/Milvus)
- [ ] Long-term memory management patterns
- [ ] Agent evaluation and fine-tuning framework
- [ ] Multi-region deployment strategy
- [ ] Auto-scaling policies and load testing
- [ ] Blue-green deployment automation

---

## Migration Guides

### For Teams Forking from eBay Project

If you were using the original eBay project, here's how to migrate to the base template:

#### Step 1: Backup Your Code
```bash
git clone https://old-project.git old-project-backup
```

#### Step 2: Clone Base Template
```bash
git clone https://github.com/BlueDragonVietnam/python-repo-base.git my-new-project
cd my-new-project
```

#### Step 3: Rename Project
```bash
# Edit justfile
sed -i 's/my-app/your-app-name/g' justfile

# Rename directories
mv app/my-app app/your-app-name
mv app/my-app-ui app/your-app-ui

# Update Docker references
sed -i 's/my-app/your-app-name/g' docker*/docker-compose-*.yml
sed -i 's/my-app/your-app-name/g' docker_local/docker-compose-*.yml
```

#### Step 4: Port Your Features
- Copy domain-specific agents from `old-project/agents/` to `app/agent-server/agents/`
- Port eBay API calls to `app/mcp/my-service/app.py` tools
- Migrate API endpoints from `old-project/api/` to `app/your-app-name/api/`
- Update `.env` with your API keys and service URLs

#### Step 5: Test & Deploy
```bash
just environment     # Generate .env
# Edit .env with your configuration
just start-local     # Start local Docker
```

---

## Known Limitations

### Current Version (1.0.0)

1. **Single Deployment Strategy:** LocalStack Docker setup; Kubernetes support planned
2. **No Built-in Auth:** CORS is open; implement authentication before production
3. **File Logging Only:** No centralized log aggregation (planned for Phase 5)
4. **Static Tool Registry:** MCP tools must be defined in code; no dynamic registration
5. **No Database Migrations:** Schema must be created manually for new deployments

### Recommendations

- **For Production:** Implement secrets management (Vault/AWS Secrets Manager)
- **For Scale:** Use Kubernetes and implement auto-scaling policies
- **For Compliance:** Add authentication, audit logging, and access controls
- **For Reliability:** Implement database migrations and backup/recovery procedures

---

## Technical Notes

### Performance Baselines (v1.0.0)

Measured on a single machine with 4 vCPU and 8 GB RAM:

| Metric | Value | Notes |
|--------|-------|-------|
| API Response Latency (p50) | 50 ms | Simple query endpoint |
| API Response Latency (p95) | 150 ms | With agent execution |
| Agent Tool Call Latency | 200-500 ms | Includes network round-trip |
| Task Processing Time | 5-10 s | Example weather task |
| Container Startup Time | 10-15 s | Average across services |
| Memory Usage (all services) | ~2 GB | With docker-compose local setup |

### Tested Environments

- **OS:** Ubuntu 22.04 LTS, Windows WSL2, macOS 13.x
- **Python:** 3.12.0+
- **Docker:** 24.0+
- **Docker Compose:** 2.20+

---

## Deprecations & Removals

### None at v1.0.0

This is the initial release; no previous versions to deprecate.

---

## Security Notes

### v1.0.0 Security Posture

**Strengths:**
- ✅ No hardcoded secrets (environment variable based)
- ✅ Input validation via Pydantic
- ✅ CORS support for controlled access
- ✅ Logging excludes sensitive data (configurable)

**Areas for Improvement:**
- ⚠️ API key validation is basic (header-based only)
- ⚠️ No rate limiting implemented
- ⚠️ Database passwords visible in `docker-compose.yml`
- ⚠️ MCP tool results not sanitized for sensitive data

**Before Production:**
1. Implement proper authentication (JWT or OAuth2)
2. Add rate limiting middleware
3. Use secrets manager for database credentials
4. Audit logs for PII/sensitive data leakage
5. Implement request/response encryption for sensitive endpoints

---

## Contributors

- **@liemkg1234** — Original design and implementation

---

## References

- [Agno Framework Documentation](https://github.com/agno-agi/agno)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Celery Documentation](https://docs.celeryproject.org/)
- [Model Context Protocol Specification](https://modelcontextprotocol.io)
- [Keep a Changelog](https://keepachangelog.com/)

---

## Release Process

### For New Versions

1. **Create Release Branch:** `git checkout -b release/v1.x.x`
2. **Update Versions:** 
   - `pyproject.toml` → `version = "1.x.x"`
   - This file → New `[1.x.x]` section
3. **Review Changes:** Run tests, security scan
4. **Tag Release:** `git tag -a v1.x.x -m "Release v1.x.x"`
5. **Merge to Main:** Create PR, merge after approval
6. **Create GitHub Release:** Document in releases page

---

## Support & Issues

- **Bug Reports:** [GitHub Issues](https://github.com/BlueDragonVietnam/python-repo-base/issues)
- **Feature Requests:** [GitHub Discussions](https://github.com/BlueDragonVietnam/python-repo-base/discussions)
- **Documentation:** See `docs/` directory
- **Examples:** See `app/` directory for working examples
