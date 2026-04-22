# Development Rules

**IMPORTANT:** Analyze the skills catalog and activate the skills that are needed for the task during the process.
**IMPORTANT:** You ALWAYS follow these principles: **YAGNI (You Aren't Gonna Need It) - KISS (Keep It Simple, Stupid) - DRY (Don't Repeat Yourself)**

## General
- **File Naming**:
  - Python files/modules: use `snake_case` (e.g. `agent_chat.py`, `detect_language.py`) — required for Python imports
  - Non-Python files (shell scripts, config, markdown, docker): use `kebab-case`
  - Names must be descriptive enough that LLMs reading file names via Grep/Glob can understand the purpose without opening the file
- **File Size Management**: Keep individual code files under 200 lines for optimal context management
  - Split large files into smaller, focused components/modules
  - Use composition over inheritance for complex widgets
  - Extract utility functions into separate modules
  - Create dedicated service classes for business logic
- When looking for docs, activate `docs-seeker` skill (`context7` reference) for exploring latest docs.
- Use `gh` bash command to interact with Github features if needed
- Use `psql` bash command to query Postgres database for debugging if needed
- Use `ai-multimodal` skill for describing details of images, videos, documents, etc. if needed
- Use `ai-multimodal` skill and `imagemagick` skill for generating and editing images, videos, documents, etc. if needed
- Use `sequential-thinking` and `debug` skills for sequential thinking, analyzing code, debugging, etc. if needed
- **[IMPORTANT]** Follow the codebase structure and code standards in `./docs` during implementation.
- **[IMPORTANT]** Do not just simulate the implementation or mocking them, always implement the real code.

## Development Environment
- **All development runs inside Docker** with `ENV=local`
- Start/stop services via Justfile automation scripts — **always prefer `just <recipe>` over raw docker commands**:
  - `just start` — build and start all local containers
  - `just stop` — stop all local containers
  - `just fmt` — format code (ruff + isort)
  - `just lint` — ruff + bandit (SAST) + pip-audit (CVE)
  - `just dependency` — regenerate requirements.txt from pyproject.toml
  - `just install` — sync venv with dependencies
  - `just scan-deps` — CVE scan on Python dependencies
  - `just scan-code` — bandit SAST scan
  - `just scan-images` — Trivy scan on Docker images (requires `./bin/trivy`)
  - `just scan-all` — run all security scans
  - `just db-migrate message="..."` — create new Alembic migration
  - `just db-upgrade` — apply pending migrations
  - `just db-downgrade` — rollback last migration
- Container name pattern: `{PROJECT_NAME}-{ENV}-{service}-1` (e.g. `my-app-local-my-app-1`)
- **After modifying code**, containers with volume mounts (local) hot-reload automatically; others need `just start` to rebuild
- **Syntax check** after editing Python: `docker exec {container} python -m py_compile {file}` or `just lint`

## Testing & Debugging on Docker
- **Prefer `curl` to test API endpoints** over writing unit test files:
  ```bash
  # Test via nginx/direct port
  curl -X POST http://localhost:8000/api/chat \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $API_SECRET_KEY" \
    -d '{"query": "hello", "stream": false, "user": {"user_id": "test", "session_id": "s1"}}'
  ```
- **Use `docker exec` to run commands inside containers**:
  ```bash
  docker exec {container} python -c "from services.chat import ChatService; print('ok')"
  docker exec {container} python -m pytest app/tests/ -v
  ```
- **Check logs** for debugging:
  ```bash
  docker logs {container} --tail 50 -f
  docker compose -p {PROJECT_NAME}-local logs -f {service}
  ```
- Only write `pytest` test files for complex business logic that cannot be tested via curl/exec

## Code Quality Guidelines
- Read and follow codebase structure and code standards in `./docs`
- Don't be too harsh on code linting, but **make sure there are no syntax errors**
- After editing Python files, run `just lint` to catch issues
- Prioritize functionality and readability over strict style enforcement
- Use try/except error handling & cover security standards
- Use `code-reviewer` agent to review code after every implementation

## Pre-commit/Push Rules
- Run `just lint` before commit (ruff + bandit + pip-audit)
- Run tests before push (DO NOT ignore failed tests just to pass the build or github actions)
- Keep commits focused on the actual code changes
- **DO NOT** commit and push any confidential information (such as dotenv files, API keys, database credentials, etc.) to git repository!
- Create clean, professional commit messages without AI references. Use conventional commit format.

## Code Implementation
- Write clean, readable, and maintainable code
- Follow established architectural patterns
- Implement features according to specifications
- Handle edge cases and error scenarios
- **DO NOT** create new enhanced files, update to the existing files directly.

## Visual Aids
- Use `/ck:preview --explain` when explaining unfamiliar code patterns or complex logic
- Use `/ck:preview --diagram` for architecture diagrams and data flow visualization
- Use `/ck:preview --slides` for step-by-step walkthroughs and presentations
- Use `/ck:preview --ascii` for terminal-friendly diagrams (no browser needed to understand)
- Add `--html` to any generation flag for self-contained HTML output (opens in browser, no server needed)
- **Plan context:** Active plan determined from `## Plan Context` in hook injection; visuals save to `{plan_dir}/visuals/`
- If no active plan, fallback to `plans/visuals/` directory
- For Mermaid diagrams, use `/mermaidjs-v11` skill for v11 syntax rules
- See `primary-workflow.md` → Step 6 for workflow integration