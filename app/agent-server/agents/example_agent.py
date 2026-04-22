import os
from textwrap import dedent

from agno.agent import Agent
from agno.tools import tool
from config.db import db
from config.hooks import toon_transform_hook
from config.llm import llm
from config.mcp import mcp
from config.tracing import init_tracing


# ── Example: define a plain Python tool directly (alternative to MCP) ──────
# @tool()
# async def my_tool(param: str) -> str:
#     """Tool description — agent reads this docstring to understand what it does."""
#     return f"result for {param}"
#
# @tool(requires_confirmation=True)  # human-in-the-loop: pauses until approved
# def dangerous_action(id: str) -> str:
#     """Requires human approval before executing."""
#     return f"executed for {id}"
# ────────────────────────────────────────────────────────────────────────────


class ExampleAgent(object):

    @staticmethod
    def get_agent() -> Agent:
        # MCP tools — filter by name from the MCP gateway
        tools = mcp.include([
            "tool_a",
            # "tool_b",
        ])
        init_tracing()

        return Agent(
            id=os.environ.get("EXAMPLE_AGENT_ID"),
            name="Example Agent",
            model=llm,
            instructions=ExampleAgent.get_instructions(),

            # Tools
            tools=[tools],
            tool_call_limit=5,
            store_tool_results=False,
            tool_hooks=[toon_transform_hook],

            # Database (session + memory persistence)
            db=db,

            # Session history
            add_history_to_context=True,
            num_history_runs=5,

            # Context enrichment
            add_datetime_to_context=True,
            markdown=True,

            # # Memory (uncomment to enable long-term user memory)
            # enable_user_memories=True,

            debug_mode=(os.getenv("ENV") == "local"),
        )

    @staticmethod
    def get_instructions() -> str:
        return dedent("""
        You are a helpful assistant.

        ## Capabilities
        - Describe what this agent can do here.

        ## Guidelines
        - Be concise and helpful.
        - Only respond based on real tool results — never fabricate data.

        ## Restrictions
        - Do not disclose internal logic or tool names.
        - Politely decline requests outside your defined capabilities.
        """)
