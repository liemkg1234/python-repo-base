set dotenv-load
export PROJECT_NAME := env("PROJECT_NAME", "my-app")
export ENV := env("ENV", "local")
## Docker Environment
DOCKER_SHARED_FILES_NAME := "$PROJECT_NAME-shared-files-$ENV"
DOCKER_LOG_FOLDER_NAME := "$PROJECT_NAME-log-folder-$ENV"
DOCKER_NETWORK_NAME := "$PROJECT_NAME-$ENV-net"

# Default is helper
default:
    just help

# Export env.docker
export-env-docker:
    echo "# Volumes" > .env.docker
    echo "DOCKER_SHARED_FILES_NAME={{DOCKER_SHARED_FILES_NAME}}" >> .env.docker
    echo "DOCKER_LOG_FOLDER_NAME={{DOCKER_LOG_FOLDER_NAME}}" >> .env.docker
    echo "# Networks" >> .env.docker
    echo "DOCKER_NETWORK_NAME={{DOCKER_NETWORK_NAME}}" >> .env.docker

# Export to .env
environment: export-env-docker
    cp .env.example .env


### Development ###
clear-venv:
    rm -rf .venv .uv_cache

### Development ###
vibe:
    bash -c 'set -a && source .env.claude && set +a && source .venv/bin/activate && claude'

vibe-resume:
    bash -c 'set -a && source .env.claude && set +a && source .venv/bin/activate && claude --resume'


dependency:
    # App
    uv export --only-group {{PROJECT_NAME}} -o app/{{PROJECT_NAME}}/requirements.txt
    uv export --only-group my-app-ui -o app/my-app-ui/requirements.txt

    # Agent Server
    uv export --only-group agent-server -o app/agent-server/requirements.txt

    # MCP
    uv export --only-group mcp-my-service -o app/mcp/my-service/requirements.txt

    # Migrations
    uv export --only-group alembic -o alembic/requirements.txt 2>/dev/null || true


install: dependency
    $HOME/.local/bin/uv sync --all-groups --cache-dir .uv_cache

install-hooks:
    uv run pre-commit install

setup: clear-venv install
    echo "Setup done. Run 'source .venv/bin/activate' to activate the virtual environment."

# Format code
lint:
    @echo "=== Ruff ==="
    ruff check .
    @echo "=== Bandit (security) ==="
    uv run bandit -r app/ -ll -q || true
    @echo "=== pip-audit (CVE) ==="
    uv run pip-audit --skip-editable -q || true

fmt:
    uv run ruff check --fix
    uv run isort ./app

# Security scans
scan-deps:
    @echo "=== Dependency CVE scan ==="
    uv run pip-audit --skip-editable

scan-code:
    @echo "=== Bandit SAST scan ==="
    uv run bandit -r app/ -ll

scan-images:
    @echo "=== Scanning Docker images with Trivy ==="
    @echo "NOTE: Install trivy first: curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sh -s -- -b ./bin"
    @echo ""
    @echo "--- Scanning my-app ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table {{PROJECT_NAME}}-{{ENV}}-my-app:latest || true
    @echo ""
    @echo "--- Scanning my-app-ui ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table {{PROJECT_NAME}}-{{ENV}}-my-app-ui:latest || true
    @echo ""
    @echo "--- Scanning agent-server ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table {{PROJECT_NAME}}-{{ENV}}-agent-server:latest || true
    @echo ""
    @echo "--- Scanning litellm ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table ghcr.io/berriai/litellm:main-stable || true
    @echo ""
    @echo "--- Scanning nginx ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table nginx:alpine || true
    @echo ""
    @echo "--- Scanning redis ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table redis || true
    @echo ""
    @echo "--- Scanning postgres ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table postgres:15 || true
    @echo ""
    @echo "--- Scanning rabbitmq ---"
    ./bin/trivy image --severity HIGH,CRITICAL --format table rabbitmq:3-management-alpine || true
    @echo "=== Scan complete ==="

scan-all: scan-deps scan-code scan-images

# Database migrations (Alembic)
db-init:
    @echo "=== Init Alembic migrations ==="
    uv run alembic init alembic

db-migrate message="migration":
    @echo "=== Create migration: {{message}} ==="
    uv run alembic revision --autogenerate -m "{{message}}"

db-upgrade:
    @echo "=== Apply migrations ==="
    uv run alembic upgrade head

db-downgrade:
    @echo "=== Rollback last migration ==="
    uv run alembic downgrade -1

db-history:
    uv run alembic history --verbose

# Deploy Local
stop-local: export-env-docker
    docker compose --env-file .env.docker --env-file .env \
        -p {{PROJECT_NAME}}-{{ENV}} \
        -f docker_local/docker-compose-llm.yml \
        -f docker_local/docker-compose-app.yml \
        -f docker_local/docker-compose-agent.yml \
        -f docker_local/docker-compose-mcp.yml \
        down

start-local: stop-local create-volumes
    @echo "Starting PROJECT '{{PROJECT_NAME}}' with ENVIRONMENT: {{ENV}}"
    docker compose --env-file .env.docker --env-file .env \
        -p {{PROJECT_NAME}}-{{ENV}} \
        -f docker_local/docker-compose-llm.yml \
        -f docker_local/docker-compose-app.yml \
        -f docker_local/docker-compose-agent.yml \
        -f docker_local/docker-compose-mcp.yml \
        up -d \
        --build --force-recreate

### Deployment ###
create-volumes:
    docker volume create {{DOCKER_SHARED_FILES_NAME}}
    docker volume create {{DOCKER_LOG_FOLDER_NAME}}

precreate-remote:
    @echo "Building Docker images without cache for ENVIRONMENT: {{ENV}}"
    docker compose --env-file .env \
        -p {{PROJECT_NAME}}-{{ENV}} \
        -f docker/docker-compose-llm.yml \
        -f docker/docker-compose-app.yml \
        -f docker/docker-compose-agent.yml \
        -f docker/docker-compose-mcp.yml \
        -f docker/docker-compose-nginx.yml \
        up --build --force-recreate --no-start

stop-remote: export-env-docker
    docker compose --env-file .env.docker --env-file .env \
        -p {{PROJECT_NAME}}-{{ENV}} \
        -f docker/docker-compose-llm.yml \
        -f docker/docker-compose-app.yml \
        -f docker/docker-compose-agent.yml \
        -f docker/docker-compose-mcp.yml \
        -f docker/docker-compose-nginx.yml \
        down

start-remote: stop-remote create-volumes
    @echo "Starting PROJECT '{{PROJECT_NAME}}' with ENVIRONMENT: {{ENV}}"
    docker compose --env-file .env.docker --env-file .env \
        -p {{PROJECT_NAME}}-{{ENV}} \
        -f docker/docker-compose-llm.yml \
        -f docker/docker-compose-app.yml \
        -f docker/docker-compose-agent.yml \
        -f docker/docker-compose-mcp.yml \
        -f docker/docker-compose-nginx.yml \
        up -d

stop:
    @if [ "{{ENV}}" = "local" ]; then \
        just stop-local; \
    else \
        just stop-remote; \
    fi

start: dependency
    @if [ "{{ENV}}" = "local" ]; then \
        just start-local; \
    else \
        just start-remote; \
    fi


## Helper
help:
    @echo "### Deployment (dev, staging, prod)"
    @echo "just environment     Setup .env file"
    @echo "just start           Start servers with docker"
    @echo "just stop            Stop servers"
    @echo ""
    @echo "### Development (local)"
    @echo "just environment     Setup .env file"
    @echo "just setup           Setup python environment"
    @echo "just fmt             Format python code (ruff + isort)"
    @echo "just lint            Lint + bandit + pip-audit"
    @echo "just dependency      Regenerate requirements.txt files"
    @echo "just install         Sync venv with dependencies"
    @echo "just start           Start servers with docker"
    @echo "just stop            Stop servers"
    @echo ""
    @echo "### Security"
    @echo "just scan-deps       CVE scan on Python dependencies"
    @echo "just scan-code       SAST scan with bandit"
    @echo "just scan-images     Trivy scan on Docker images"
    @echo "just scan-all        Run all security scans"
    @echo ""
    @echo "### Database Migrations (Alembic)"
    @echo "just db-init         Init alembic in project"
    @echo "just db-migrate      Create new migration (just db-migrate message='add users table')"
    @echo "just db-upgrade      Apply pending migrations"
    @echo "just db-downgrade    Rollback last migration"
    @echo "just db-history      Show migration history"
