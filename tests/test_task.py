
from models.task import Task


def test_task_creation():
    task = Task("Create homepage", 1, 2)

    assert task.title == "Create homepage"
    assert task.completed is False


def test_complete_task():
    task = Task("Create homepage", 1, 2)

    task.complete_task()

    assert task.completed is True


def test_add_contributor():
    task = Task("Create homepage", 1, 2)

    task.add_contributor(3)

    assert 3 in task.contributors
