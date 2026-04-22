from enum import Enum


class EvalType(str, Enum):
    ACCURACY = "accuracy"
    PERFORMANCE = "performance"
    RELIABILITY = "reliability"

    def __str__(self) -> str:
        return str(self.value)
