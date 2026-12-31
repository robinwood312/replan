from dataclasses import dataclass
from datetime import date

@dataclass
class Assignment:
    id: int
    name: str
    estimated_minutes: int
    due_date: date

    def __post_init__(self):
        if self.estimated_minutes <= 0:
            raise ValueError("estimated_minutes must be positive")