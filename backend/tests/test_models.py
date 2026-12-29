import pytest
from replan.models import Assignment

def test_assignment_zero_pages():
    with pytest.raises(ValueError):
        Assignment(name="X", length=0, due_date=0)