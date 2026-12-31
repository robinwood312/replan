from datetime import datetime
from datetime import date
import pytest
from replan.models import Assignment
from replan.models import AvailabilityWindow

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

def test_availabilitywindow_rejects_end_before_start():
    with pytest.raises(ValueError):
        AvailabilityWindow(start=datetime(2027, 1, 15, 20, 0), end=datetime(2027, 1, 15, 18, 0))


def test_availabilitywindow_stores_valid_values():

    assignment = AvailabilityWindow(start=datetime(2027, 1, 15, 18, 0), end=datetime(2027, 1, 15, 20, 0))

    assert assignment.start == datetime(2027, 1, 15, 18, 0)
    assert assignment.end == datetime(2027, 1, 15, 20, 0)
