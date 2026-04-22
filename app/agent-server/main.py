import os

from agents.example_agent import ExampleAgent
from agno.os import AgentOS
from fastapi.middleware.cors import CORSMiddleware

# AgentOS — register all agents here
agent_os = AgentOS(agents=[
    ExampleAgent.get_agent(),
])

# Get the FastAPI app for the AgentOS
app = agent_os.get_app()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://os.agno.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__ == "__main__":
    agent_os.serve(
        app="main:app",
        host="0.0.0.0",
        port=8000,
        reload=(os.getenv("ENV") == "local")
)
