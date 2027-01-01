from dataclasses import dataclass
from datetime import datetime

@dataclass
class Assignment:
    id: int
    name: str
    estimated_minutes: int
    due_date: datetime


    def __post_init__(self):
        if self.estimated_minutes <= 0:
            raise ValueError("estimated_minutes must be positive")

@dataclass
class AvailabilityWindow:
    start: datetime
    end: datetime

    def __post_init__(self):
        if self.start >= self.end:
            raise ValueError("end must be after start")

@dataclass
class StudySession:
    assignment_id: id
    start: datetime
    end: datetime

    def __post_init__(self):
        if self.start >= self.end:
            raise ValueError("end must be after start")
