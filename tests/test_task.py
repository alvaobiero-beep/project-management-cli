from models.task import Task


def test_task_creation():
    task = Task("Create homepage", 1, 2)

    assert task.title == "Create homepage"
    assert task.task_id == 1
    assert task.project_id == 2
    assert task.completed is False


def test_complete_task():
    task = Task("Create homepage", 1, 2)

    task.complete_task()

    assert task.completed is True


def test_add_contributor():
    task = Task("Create homepage", 1, 2)

    task.add_contributor(3)

    assert 3 in task.contributors


def test_duplicate_contributor():
    task = Task("Create homepage", 1, 2)

    task.add_contributor(3)
    task.add_contributor(3)

    assert task.contributors == [3]


def test_task_to_dict():
    task = Task("Create homepage", 1, 2)

    result = task.to_dict()

    assert result["id"] == 1
    assert result["title"] == "Create homepage"
    assert result["completed"] is False
    assert result["contributors"] == []