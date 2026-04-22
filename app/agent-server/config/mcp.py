import os

from agno.tools.mcp import MCPTools


def include(self, tools: list[str]) -> "MCPTools":
    return MCPTools(
        url=self.url,
        transport=self.transport,
        include_tools=tools,
    )

MCPTools.include = include


# Agents
mcp = MCPTools(
    url=os.getenv("MCP_GATEWAY_BASE_URL"),
    transport="streamable-http",
)
# try:
#     asyncio.run(mcp.connect())
# except Exception as e:
#     print(f"MCP connect failed: {e}")
#     raise SystemExit(1)  # <-- container sẽ exit
