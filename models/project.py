
class Project:
    def __init__(self, title, project_id, user_id):
        self.title = title
        self.project_id = project_id
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task_id):
        self.tasks.append(task_id)

    def to_dict(self):
        return {
            "id": self.project_id,
            "title": self.title,
            "user_id": self.user_id,
            "tasks": self.tasks
        }
