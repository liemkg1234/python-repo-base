from enum import Enum


class EvalFilterType(str, Enum):
    AGENT = "agent"
    TEAM = "team"
    WORKFLOW = "workflow"

    def __str__(self) -> str:
        return str(self.value)
