from datetime import date
import pytest
from replan.models import Assignment

def test_assignment_rejects_zero_minutes():
    with pytest.raises(ValueError):
        Assignment(id=1, name="X", estimated_minutes=0, due_date=date(2027, 1, 15))

def test_assignment_stores_valid_values():
    due = date(2027, 1, 15)

    assignment = Assignment(id=1, name="X", estimated_minutes=60, due_date=due)

    assert assignment.id == 1
    assert assignment.name == "X"
    assert assignment.estimated_minutes == 60
    assert assignment.due_date == due