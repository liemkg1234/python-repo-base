# Research Report: Những gì cần thêm để hoàn thiện Python AI Base Template

**Date:** 2026-04-22 | **Scope:** Production-readiness gaps

---

## Executive Summary

Template hiện tại có đủ foundation (FastAPI, Agno, MCP, Celery, Docker). Còn **4 nhóm gap chính** trước khi dùng production: Security, Observability, Testing infrastructure, và Missing local services. Hầu hết là config/integration, không phải rewrite lớn.

---

## Gap Analysis

### 🔴 Critical (cần có trước production)

#### 1. Security — Rate Limiting
- **Thiếu:** Không có rate limiting trên API endpoints
- **Risk:** API bị abuse, DDoS
- **Fix:** Thêm `slowapi` (Redis-backed) vào `my-app`
```python
from slowapi import Limiter
from slowapi.util import get_remote_address
limiter = Limiter(key_func=get_remote_address)

@router.post("/chat")
@limiter.limit("10/minute")
async def chat(...): ...
```

#### 2. Security — HTTP Security Headers
- **Thiếu:** Không có `Strict-Transport-Security`, `X-Content-Type-Options`, CORS config rõ ràng
- **Fix:** Thêm middleware vào `main.py`
```python
from fastapi.middleware.cors import CORSMiddleware
app.add_middleware(CORSMiddleware, allow_origins=[...])
```

#### 3. `.env.example` outdated
- **Thiếu:** Vẫn còn `EBAY_*` vars, chưa có `CHAT_MODEL`, `EXAMPLE_AGENT_ID`
- **Fix:** Sync lại với `config/env.py` hiện tại

#### 4. `docker_local` thiếu agent + MCP compose files
- **Thiếu:** `docker_local/docker-compose-agent.yml`, `docker_local/docker-compose-mcp.yml`
- Justfile `start-local` đang reference chúng nhưng files không tồn tại → `just start` sẽ fail
- **Fix:** Tạo 2 files đó cho local (không có nginx, có hot-reload volume)

---

### 🟡 Important (cần có cho development tốt)

#### 5. Celery Worker trong `docker_local`
- **Thiếu:** `docker_local` không có worker service
- Queue system hiện tại chỉ chạy được ở remote
- **Fix:** Thêm `docker-compose-queue.yml` cho local (Redis + RabbitMQ + worker_a)

#### 6. Database Migration
- **Thiếu:** Không có tool migration (Alembic) cho PostgreSQL của agent-server
- Agno tự tạo tables nhưng custom schema changes sẽ cần migration
- **Fix:** Thêm Alembic hoặc ít nhất init SQL script

#### 7. Structured Logging
- **Thiếu:** Chưa rõ format log (JSON vs plain text) — Grafana Alloy cần structured logs để parse tốt
- **Fix:** Config `log.py` output JSON format cho production

#### 8. Input Validation — File Upload Size
- **Thiếu:** `chat_image.py` không giới hạn file size
- OWASP: reject requests > limit với 413
- **Fix:** Thêm `max_size` validation trong upload endpoint

---

### 🟢 Nice to have (hoàn thiện template)

#### 9. Health Check chi tiết
- Hiện tại: `GET /health` trả OK đơn giản
- **Nên thêm:** Check dependencies (Redis, RabbitMQ, Agent Server, DB)
```json
{
  "status": "ok",
  "dependencies": {
    "redis": "ok",
    "agent_server": "ok",
    "db": "ok"
  }
}
```

#### 10. `just test` recipe
- **Thiếu:** Không có automation script để chạy curl tests
- **Fix:** Thêm `just test` vào justfile chạy smoke tests cơ bản

#### 11. `.env.example` — REDIS_URL / RABBITMQ_URL dùng literal string
- Hiện tại: `REDIS_URL=redis://:REDIS_PASSWORD@redis:6379/0` — sẽ fail vì không substitute
- **Fix:** Comment rõ là phải thay thủ công, hoặc dùng justfile để generate

#### 12. LLM Gateway config — thiếu Bedrock/Anthropic models
- `conf-gateway.yaml` chỉ có Upstage Solar
- `.env.example` có `ANTHROPIC_API_KEY`, `AWS_BEARER_TOKEN_BEDROCK` nhưng không có model tương ứng
- **Fix:** Thêm commented-out examples cho Anthropic + Bedrock

#### 13. `pyproject.toml` — worker_a missing dependency group
- **Thiếu:** Không có group `worker-a` trong pyproject.toml
- `just dependency` sẽ không generate `app/workers/worker_a/requirements.txt`

---

## Priority Order

| # | Item | Effort | Impact |
|---|---|---|---|
| 1 | Fix `.env.example` | 15 min | 🔴 Unblock setup |
| 2 | Tạo `docker_local` agent + mcp compose | 30 min | 🔴 Unblock `just start` |
| 3 | Rate limiting | 1h | 🔴 Security |
| 4 | Celery/Queue trong docker_local | 1h | 🟡 Dev workflow |
| 5 | `just test` recipe + curl smoke tests | 30 min | 🟡 Dev workflow |
| 6 | Health check chi tiết | 30 min | 🟡 Observability |
| 7 | worker_a dependency group | 15 min | 🟡 Build |
| 8 | File upload size limit | 15 min | 🟡 Security |
| 9 | LLM gateway Bedrock/Anthropic examples | 15 min | 🟢 DX |
| 10 | Structured logging JSON | 1h | 🟢 Observability |
| 11 | Alembic/DB migration | 2h | 🟢 Long-term |

---

## Unresolved Questions
- Vector DB (Qdrant?) — `.env.example` có `EMBEDDING_MODEL` nhưng không có vector DB service. Có plan dùng RAG không?
- `docker_local` có cần agent-server hot-reload (volume mount) như my-app không?
- `WORKER_DRPROMPT_INDEX` env var trong `docker-compose-queue.yml` — tên cũ chưa đổi
