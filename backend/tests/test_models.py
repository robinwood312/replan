from datetime import datetime
from datetime import date
import pytest
from replan.models import Assignment
from replan.models import AvailabilityWindow
from replan.models import StudySession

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

    window = AvailabilityWindow(start=datetime(2027, 1, 15, 18, 0), end=datetime(2027, 1, 15, 20, 0))

    assert window.start == datetime(2027, 1, 15, 18, 0)
    assert window.end == datetime(2027, 1, 15, 20, 0)

def test_studysession_rejects_end_before_start():
    with pytest.raises(ValueError):
        StudySession(assignment_id=3, start=datetime(2027, 1, 15, 20, 0), end=datetime(2027, 1, 15, 18, 0))

def test_studysession_stores_valid_values():
    session = StudySession(assignment_id=4, start=datetime(2027, 1, 15, 18, 0), end=datetime(2027, 1, 15, 20, 0))

    assert session.start == datetime(2027, 1, 15, 18, 0)
    assert session.end == datetime(2027, 1, 15, 20, 0)