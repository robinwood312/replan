import pytest
from replan.models import Assignment

def test_assignment_zero_minutes():
    with pytest.raises(ValueError):
        Assignment(id=1, name="X", estimated_minutes=0, due_date=0)