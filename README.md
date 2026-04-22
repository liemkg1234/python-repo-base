# Python AI App — Base Template

A production-ready base template for Python AI applications. Includes a FastAPI backend, Streamlit UI demo, AI agent server (Agno), MCP server, Celery workers, and scheduled cronjobs — all containerized with Docker Compose.

> Fork this repo, rename `my-app` to your project name, and start building.

---

## 🚀 Quick Start

### 1. Install `just`
```bash
curl -fsSL https://just.systems/install.sh | bash -s -- --to /usr/local/bin
```

### 2. Configure environment
```bash
just environment   # Copies .env.example → .env
# Edit .env and fill in your keys
```

### 3. Start
```bash
just start         # Starts local or remote based on ENV variable
```

> Set `ENV=local` in `.env` for local Docker deployment, or `ENV=dev/staging/prod` for remote.

---

## 🛠️ Development

```bash
just help          # Show all available commands
just setup         # Create Python venv and install dependencies (requires Python 3.12)
just fmt           # Format code with ruff + isort
just lint          # Lint check
just dependency    # Regenerate requirements.txt files from pyproject.toml
just vibe          # Launch Claude Code (AI-assisted development)
```

---

## 🔧 Customization Guide

| What to change | Where |
|---|---|
| Project name | `justfile` → `PROJECT_NAME`, `pyproject.toml` → `[project].name` |
| App logic | `app/my-app/` — rename dir and update docker-compose files |
| Agent instructions | `app/agent-server/agents/example_agent.py` |
| MCP server tools | `app/mcp/my-service/app.py` |
| API routes | `app/my-app/api/router.py` |
| Environment variables | `.env.example`, `app/my-app/config/env.py` |
| UI demo | `app/my-app-ui/Chat_Search.py` |

---

## 📁 Project Structure

```
📁 app
    ├── 🗂️ my-app                      # ⚙️ Main FastAPI Application
    │     ├── 📁 api
    │     │     ├── 📁 search_product  # Example: chat endpoints
    │     │     ├── 🐍 monitoring.py
    │     │     ├── 🐍 queue.py
    │     │     └── 🐍 router.py
    │     ├── 📁 config
    │     │     ├── 🐍 env.py          # All env vars (pydantic-settings)
    │     │     ├── 🐍 log.py          # Logging config
    │     │     ├── 🐍 sec.py          # API key auth
    │     │     └── 🐍 tracing.py
    │     ├── 📁 common                # Shared utilities
    │     │     └── 🗂️ agno_client     # Generated Agno Agent OS client
    │     ├── 📁 schemas               # Pydantic request/response models
    │     ├── 📁 services              # Business logic
    │     ├── 🐍 celery_app.py         # Celery queue setup
    │     ├── 📄 Dockerfile
    │     └── 🐍 main.py
    ├── 🗂️ my-app-ui                   # 🖥️ Streamlit UI Demo
    │     ├── 📁 api                   # API client to my-app
    │     ├── 🐍 Chat_Search.py        # Main Streamlit page
    │     ├── 📄 Dockerfile
    │     └── 📄 requirements.txt
    ├── 🗂️ agent-server                # 🤖 AI Agent Server (Agno)
    │     ├── 📁 agents
    │     │     └── 🐍 example_agent.py   # ← Define your agent here
    │     ├── 📁 config
    │     │     ├── 🐍 db.py          # PostgreSQL (agent memory/sessions)
    │     │     ├── 🐍 llm.py         # LLM model config
    │     │     ├── 🐍 mcp.py         # MCP tools config
    │     │     ├── 🐍 tracing.py
    │     │     └── 📄 pricing.json
    │     ├── 📄 Dockerfile
    │     └── 🐍 main.py
    ├── 🗂️ mcp                         # 🔌 MCP Server
    │     └── 🗂️ my-service            # ← Your MCP tools here
    ├── 🗂️ workers                     # 🐝 Celery Workers
    │     └── 🗂️ worker_a
    │           ├── 📁 base
    │           ├── 🐍 celery_app.py
    │           ├── 📄 Dockerfile
    │           └── 🐍 main.py
    └── 🗂️ cronjobs                    # ⏰ Scheduled Jobs (APScheduler)
          ├── 🗂️ collect_keywords_from_gg_trends  # Example cronjob
          ├── 📄 Dockerfile
          └── 🐍 main.py

📁 docker                              # 🐳 Remote Deployment
    ├── 📄 docker-compose-app.yml      # Main app + UI + monitoring
    ├── 📄 docker-compose-agent.yml    # Agent server
    ├── 📄 docker-compose-llm.yml      # LLM gateway
    ├── 📄 docker-compose-mcp.yml      # MCP gateway + server
    ├── 📄 docker-compose-nginx.yml    # Reverse proxy
    ├── 📄 docker-compose-queue.yml    # Redis + RabbitMQ
    └── 📁 config                      # nginx, grafana alloy, LLM gateway configs

📁 docker_local                        # 🐳 Local Development
    ├── 📄 docker-compose-app.yml      # App + UI (with hot-reload volumes)
    └── 📄 docker-compose-llm.yml

📄 .env.example                        # ← Copy to .env and fill in
📄 pyproject.toml                      # 📦 All dependency groups
📝 justfile                            # ⚡ Automation scripts
📄 ruff.toml                           # 🪶 Python linting rules
```

---

## ⚙️ Tech Stack

### Core
- **Python 3.12** — uv, pyproject.toml for package management
- **FastAPI** — main application server
- **Streamlit** — UI demo / internal tooling
- **Ruff + isort** — linting and formatting
- **pytest** — testing

### AI Layer
- **Agent Server**: [Agno](https://github.com/agno-agi/agno) framework — multi-agent with memory, sessions, tool use
- **MCP Server**: [FastMCP](https://github.com/jlowin/fastmcp) — expose external APIs as MCP tools
- **LLM Gateway**: OpenAI-compatible gateway (configurable provider)
- **Tracing**: Langfuse + OpenLit

### Queue & Workers
- **Celery** — task queue for async/background jobs
- **RabbitMQ** — message broker
- **Redis** — result backend + cache

### Infrastructure
- **Docker + Docker Compose** — separate local/remote configs
- **Nginx** — reverse proxy (remote only)
- **Grafana Alloy** — log/metrics collection → Loki + Prometheus

![Queue Pipeline](images/queue_pipeline.png)
