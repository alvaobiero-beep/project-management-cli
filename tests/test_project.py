
from models.project import Project


def test_project_creation():
    project = Project("Website", 1, 2)

    assert project.title == "Website"
    assert project.project_id == 1
    assert project.user_id == 2


def test_add_task():
    project = Project("Website", 1, 2)

    project.add_task(5)

    assert 5 in project.tasks


def test_project_to_dict():
    project = Project("Website", 1, 2)

    result = project.to_dict()

    assert result["title"] == "Website"
    assert result["tasks"] == []
