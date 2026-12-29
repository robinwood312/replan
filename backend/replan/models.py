from dataclasses import dataclass
from datatime import date

@dataclass
class Assignment:
    name: str
    length: int
    due_date: int

    def __post_init__(self):
        if self.length <= 0:
            raise ValueError("length must be positive")