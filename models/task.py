
class Task:
    def __init__(self, title, task_id, project_id):
        self.title = title
        self.task_id = task_id
        self.project_id = project_id
        self.completed = False
        self.contributors = []

    def complete_task(self):
        self.completed = True

    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def to_dict(self):
        return {
            "id": self.task_id,
            "title": self.title,
            "project_id": self.project_id,
            "completed": self.completed,
            "contributors": self.contributors
        }
