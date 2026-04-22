# Quickstart Guide

Get your AI application running in 15 minutes.

---

## Prerequisites

- **Python 3.12+** (for local development)
- **Docker & Docker Compose** (for containerized deployment)
- **Git** (for version control)
- **Just** (automation tool)

### Install Just

```bash
# macOS
brew install just

# Ubuntu/Debian
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin

# Windows (WSL2)
curl --proto '=https' --tlsv1.2 -sSf https://just.systems/install.sh | bash -s -- --to ~/.local/bin
```

---

## Step 1: Clone or Fork

Fork this repository to your GitHub account, then clone locally:

```bash
git clone https://github.com/YOUR-USERNAME/python-repo-base.git
cd python-repo-base
```

**For first-time setup, continue. For existing users, jump to "Start Local".**

---

## Step 2: Configure Environment (First Time Only)

### Generate configuration files:

```bash
just environment
```

This creates `.env` and `.env.docker` from templates.

### Edit `.env` with your settings:

```bash
# Edit with your editor
nano .env
```

**Required fields to fill in:**

```env
# Application
PROJECT_NAME=my-app
ENV=local                          # local, dev, staging, or prod
LOG_LEVEL=DEBUG                    # DEBUG, INFO, WARNING, ERROR

# AI Provider
AI_GATEWAY_BASE_URL=http://llm-gateway:8100
AI_GATEWAY_API_KEY=sk-...          # Your API key
AI_DEFAULT_PROVIDER=openai         # openai, anthropic, bedrock, etc.
ANTHROPIC_API_KEY=sk-ant-...       # If using Anthropic

# Agent Server
AGENT_SERVER_BASE_URL=http://agent-server:8001
AGENT_SERVER_API_KEY=your-key-here
EXAMPLE_AGENT_ID=example-agent

# Queue System
REDIS_URL=redis://redis:6379/0
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672/
RABBITMQ_URL_MANAGEMENT=http://rabbitmq:15672

# Database
DATABASE_URL=postgresql://postgres:password@postgres:5432/agent_db

# AWS (if using)
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_REGION=us-east-1
```

> **Security Note:** Never commit `.env` to git. It's in `.gitignore` for protection.

---

## Step 3: Start Local Environment

### Option A: Docker Compose (Recommended for first-time)

Start all services with one command:

```bash
just start-local
```

**What this does:**
- Builds all Docker images
- Starts 8+ services (API, UI, agent, workers, queue, database, etc.)
- Creates volumes for logs and files
- Initializes database schema

**Wait for services to be ready** (30-60 seconds):

```bash
# Check status
docker compose ps

# View logs
docker compose logs -f my-app
```

### Option B: Local Python Venv (For development)

If you prefer running Python directly:

```bash
# Setup virtual environment
just setup

# Activate it
source .venv/bin/activate

# Install dependencies
just install

# Run the app
cd app/my-app
python -m uvicorn main:app --reload

# In another terminal, run the agent server
cd app/agent-server
python main.py
```

---

## Step 4: Verify Everything Works

### Test API Health

```bash
curl http://localhost:8000/health
```

**Expected response:**
```json
{"status": "ok"}
```

### Test the UI

Open in browser:
- **Streamlit UI:** http://localhost:3000
- **API Docs:** http://localhost:8000/docs

### Test the Agent

Try a simple request:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: your-api-key" \
  -d '{
    "message": "Hello, tell me about yourself",
    "session_id": "test-session"
  }'
```

---

## Step 5: Make Your First Changes

### Option A: Rename the Project

**Update all references from "my-app" to "your-app-name":**

```bash
# Edit justfile
sed -i 's/my-app/your-app-name/g' justfile

# Rename directories
mv app/my-app app/your-app-name
mv app/my-app-ui app/your-app-ui

# Update docker-compose files
find docker* -name "*.yml" -exec sed -i 's/my-app/your-app-name/g' {} \;

# Update pyproject.toml
sed -i 's/name = "my-app"/name = "your-app-name"/g' pyproject.toml
```

### Option B: Add Your Own Endpoint

**File:** `app/my-app/api/my_feature.py`

```python
from fastapi import APIRouter
from schemas.chat import ChatRequest, ChatResponse

router = APIRouter(prefix="/my-feature", tags=["my-feature"])

@router.post("/endpoint")
async def my_endpoint(request: ChatRequest) -> ChatResponse:
    """Your custom endpoint."""
    return ChatResponse(
        response=f"Echo: {request.message}",
        session_id=request.session_id or "new",
        timestamp=datetime.now()
    )
```

**Register it in** `app/my-app/api/router.py`:

```python
from api.my_feature import router as my_feature_router

router.include_router(my_feature_router)
```

**Test it:**

```bash
curl -X POST http://localhost:8000/my-feature/endpoint \
  -H "Content-Type: application/json" \
  -d '{"message": "Test"}'
```

---

## Common Tasks

### Format Code

```bash
just fmt        # Format + sort imports
just lint       # Check for issues
```

### View Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f my-app

# Watch for errors
docker compose logs -f my-app | grep ERROR
```

### Stop Services

```bash
just stop-local
```

### Reset Everything

```bash
# Stop and remove containers/volumes
just stop-local
docker volume rm $(docker volume ls -q | grep my-app)

# Start fresh
just start-local
```

### Access Database

```bash
# Connect to PostgreSQL
docker exec -it postgres psql -U postgres -d agent_db

# View tables
\dt

# Query agent sessions
SELECT * FROM agent_session;
```

### Monitor Task Queue

```bash
# RabbitMQ management UI
# Open: http://localhost:15672
# User: guest / Pass: guest

# Redis CLI
docker exec -it redis redis-cli
> KEYS *
> GET task-result-123
```

---

## Customize Your Agent

**File:** `app/agent-server/agents/example_agent.py`

### Step 1: Update instructions

```python
@staticmethod
def get_instructions() -> str:
    return """
    You are a helpful assistant specialized in product search.
    
    ## Capabilities
    - Search for products on eBay
    - Compare prices across listings
    - Provide recommendations based on budget
    
    ## Guidelines
    - Always provide sources for information
    - Be honest about product limitations
    - Suggest alternatives if primary option unavailable
    
    ## Restrictions
    - Do not perform transactions
    - Do not collect user personal data
    """
```

### Step 2: Add tools

Edit `config/mcp.py` to register available tools:

```python
# In agent creation
tools = mcp.include([
    "search_products",      # Search eBay
    "get_product_details",  # Fetch product info
    "check_inventory",      # Check stock status
])
```

### Step 3: Deploy changes

```bash
# Rebuild agent service
docker compose up --build agent-server

# Or restart to pick up code changes (hot-reload in local mode)
docker compose restart agent-server
```

---

## Deploy to Remote

### Prerequisites

- Remote server with Docker and Docker Compose
- Domain name (optional)
- SSL certificates (for HTTPS)

### Deploy Steps

```bash
# Set production environment
export ENV=prod

# Generate config for production
just environment

# Edit .env with production secrets
nano .env

# Build images
just precreate-remote

# Deploy to remote
just start-remote
```

### Verify Remote Deployment

```bash
# SSH into server
ssh user@your-domain.com

# Check services
docker compose ps

# View logs
docker compose logs -f my-app

# Test API
curl https://your-domain.com/health
```

---

## Troubleshooting

### Problem: Port Already in Use

```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>

# Or change port in .env
APP_PORT=8001
```

### Problem: Docker Image Build Fails

```bash
# Clean build cache
docker system prune -a

# Rebuild
just start-local
```

### Problem: Database Connection Error

```bash
# Check PostgreSQL is running
docker compose ps postgres

# Verify connection string in .env
# Format: postgresql://user:password@host:port/database

# Test connection
docker exec -it postgres psql -U postgres -d agent_db -c "SELECT 1;"
```

### Problem: Agent Server Won't Start

```bash
# Check logs
docker compose logs agent-server

# Verify Agno installation
docker compose exec agent-server pip list | grep agno

# Check database connectivity
docker compose exec agent-server python -c "from config.db import db; print(db)"
```

### Problem: Queue Tasks Not Processing

```bash
# Check RabbitMQ
docker compose ps rabbitmq
docker compose logs rabbitmq

# Check Redis
docker compose exec redis redis-cli ping

# Verify worker is running
docker compose logs worker_a

# Check task queue
docker compose exec redis redis-cli
> KEYS celery*
> GET celery-task-meta-*
```

### Problem: Memory Issues

```bash
# Check resource usage
docker stats

# Increase Docker memory limit
# Edit Docker Desktop settings or docker-compose.yml

# In docker-compose.yml
services:
  my-app:
    deploy:
      resources:
        limits:
          memory: 2G
```

---

## Next Steps

1. **Read Architecture:** See `docs/system-architecture.md`
2. **Follow Code Standards:** See `docs/code-standards.md`
3. **Check Roadmap:** See `docs/development-roadmap.md`
4. **Explore Examples:** Look at `app/*/` directories for patterns
5. **Write Tests:** Add to `app/*/tests/` directory
6. **Deploy:** When ready, use `just start-remote`

---

## Development Tips

### Use Claude Code for Development

```bash
# Activate Claude interactive development
just vibe

# With resume capability
just vibe-resume
```

### Hot Reload

Local development mode automatically reloads Python code changes:

```bash
# FastAPI auto-reloads on file changes
# Streamlit refreshes on save
# Agent server requires restart (no auto-reload)
```

### Debug Agent Execution

Enable debug mode in `agents/example_agent.py`:

```python
return Agent(
    ...
    debug_mode=True,  # Set to True for verbose output
)
```

### Profile Performance

```bash
# Add timing to endpoint
import time

@router.post("/endpoint")
async def endpoint(request):
    start = time.time()
    result = await process(request)
    elapsed = time.time() - start
    logger.info(f"Endpoint took {elapsed:.2f}s")
    return result
```

---

## Getting Help

### Documentation
- `docs/system-architecture.md` — System design
- `docs/code-standards.md` — Code conventions
- `docs/codebase-summary.md` — Directory structure
- `README.md` — Project overview

### Resources
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Agno Framework](https://github.com/agno-agi/agno)
- [Celery Documentation](https://docs.celeryproject.org)
- [Docker Compose Guide](https://docs.docker.com/compose)

### Issues & Questions
- Open issue on GitHub
- Check existing issues for solutions
- Join discussions for questions

---

## Quick Reference

```bash
# Setup & Install
just environment          # Generate .env
just setup               # Create venv
just install             # Install deps
just install-hooks       # Pre-commit hooks

# Development
just fmt                 # Format code
just lint                # Check code
just vibe                # Claude Code IDE

# Local Deployment
just start-local         # Start all services
just stop-local          # Stop all services
just logs                # View all logs

# Remote Deployment
just precreate-remote    # Build images
just start-remote        # Deploy
just stop-remote         # Stop

# Testing
pytest app/my-app/tests/ # Run tests

# Cleaning
just clear-venv          # Remove venv
docker system prune -a   # Clean Docker
```

---

## You're Ready!

Your AI application is now running. Start building features, add your domain logic, and deploy to production when ready.

**Happy coding!**
