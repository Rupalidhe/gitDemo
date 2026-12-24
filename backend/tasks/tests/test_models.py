from readline import backend

import pytest
from tasks.models import Task
 
 
def test_str_returns_title():
    task = Task(title="Buy milk")
    assert str(task) == "Buy milk"
 
 
@pytest.mark.django_db
def test_new_task_is_pending_by_default():
    task = Task.objects.create(title="Buy milk")
    assert task.is_completed is False

