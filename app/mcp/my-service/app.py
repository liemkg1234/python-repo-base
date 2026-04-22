import asyncio
import base64
import logging
import os
import time
from typing import AsyncGenerator, Optional

import httpx
import uvicorn
from fastmcp import FastMCP
from fastmcp.utilities.logging import get_logger
from httpx import Auth
from starlette.responses import JSONResponse

to_client_logger = get_logger(name="fastmcp.server.context.to_client")
to_client_logger.setLevel(level=logging.DEBUG)
# =============================
# OAuth2 Token Manager
# =============================
class ServiceAuthManager:
    def __init__(self, client_id: str, client_secret: str, retries: int = 3, timeout: float = 10.0):
        self.client_id = client_id
        self.client_secret = client_secret
        self.token: Optional[str] = None
        self.expires_at: float = 0.0
        self.retries = retries
        self.timeout = timeout

    async def get_token(self) -> str:
        if self.token and time.time() < self.expires_at - 60:
            return self.token
        await self.refresh_token()
        return self.token

    async def refresh_token(self):
        basic_auth = base64.b64encode(
            f"{self.client_id}:{self.client_secret}".encode()
        ).decode()

        headers = {
            "Content-Type": "application/x-www-form-urlencoded",
            "Authorization": f"Basic {basic_auth}",
        }

        data = {
            "grant_type": "client_credentials",
            "scope": "https://api.ebay.com/oauth/api_scope",
        }

        for attempt in range(1, self.retries + 1):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    resp = await client.post(
                        "https://api.ebay.com/identity/v1/oauth2/token",
                        headers=headers,
                        data=data,
                    )
                    resp.raise_for_status()
                    payload = resp.json()
                    self.token = payload["access_token"]
                    self.expires_at = time.time() + int(payload["expires_in"])
                    print(f"[AUTH] Got new token valid for {payload['expires_in']}s")
                    return
            except (httpx.ConnectTimeout, httpx.ReadTimeout, httpx.HTTPStatusError, httpx.RequestError) as e:
                print(f"[AUTH][Attempt {attempt}] Failed: {e}")
                if attempt == self.retries:
                    raise
                await asyncio.sleep(2 ** attempt)  # Exponential backoff


# =============================
# 🔑 Custom httpx Auth cho Dynamic Token
# =============================
class ServiceAuth(Auth):
    def __init__(self, auth_manager: ServiceAuthManager):
        super().__init__()
        self.auth_manager = auth_manager

    async def async_auth_flow(self, request: httpx.Request) -> AsyncGenerator[httpx.Request, httpx.Response]:
        # Refresh token before each request if needed
        token = await self.auth_manager.get_token()
        request.headers["Authorization"] = f"Bearer {token}"
        yield request


# =============================
# 🚀 Create MCP instance
# =============================
async def create_mcp():
    # Fetch OpenAPI spec for the external service
    async with httpx.AsyncClient() as client:
        resp = await client.get(
            os.getenv("SERVICE_OPENAPI_SPEC_URL", "https://api.example.com/openapi.json")
        )
        resp.raise_for_status()
        spec = resp.json()

    auth_manager = ServiceAuthManager(
        client_id=os.getenv("SERVICE_CLIENT_ID"),
        client_secret=os.getenv("SERVICE_CLIENT_SECRET"),
    )
    api_client = httpx.AsyncClient(
        base_url=os.getenv("SERVICE_API_BASE_URL", "https://api.example.com"),
        auth=ServiceAuth(auth_manager),
        timeout=30.0,
    )

    mcp = FastMCP.from_openapi(
        openapi_spec=spec,
        client=api_client,
        name="My Service MCP",
    )

    return mcp


# =============================
# 🧭 Entry Point
# =============================
mcp = asyncio.run(create_mcp())
mcp_app = mcp.http_app(path="/mcp")

# ✅ Add /health route
@mcp_app.route("/health")
async def health_check(request):
    return JSONResponse({"status": "ok"})

if __name__ == "__main__":
    uvicorn.run(mcp_app, host="0.0.0.0", port=8000)

# @mcp.custom_route("/health", methods=["GET"])
# async def health_check(request: Request) -> PlainTextResponse:
#     return PlainTextResponse("OK")
#
#
# if __name__ == "__main__":
#     mcp.run(transport="http", host="0.0.0.0", port=8000)
