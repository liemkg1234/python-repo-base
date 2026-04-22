import os
from textwrap import dedent

from agno.db.postgres import PostgresDb
from agno.memory import MemoryManager
from config.llm import llm

db_url = f"postgresql://{os.environ['AGENT_POSTGRES_USER']}:{os.environ['AGENT_POSTGRES_PASSWORD']}@agent-db:5432/{os.environ['AGENT_POSTGRES_DB']}"

db = PostgresDb(
    db_url=db_url,
    memory_table="memory_table",
    session_table="session_table",
)


# Memory
additional_instructions = dedent("""
    When recalling user memories, describe them in the past tense to reflect previous user actions or preferences.
    For example, use phrases like "the user previously searched for...", "the user was interested in...", 
    or "the user had preferred...".

    Focus on details about shopping preferences such as desired product type, budget range, preferred brands,
    specifications, and recent interests.

    Summarize user intent concisely but retain all useful context for future recommendations.
    Prioritize recalling what the user has already done or liked to help refine future search and product suggestions.
""")

memory_manager = MemoryManager(
    db=db,
    model=llm,
    additional_instructions=additional_instructions,
)
