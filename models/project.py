
class Project:
    def __init__(self, title, project_id, user_id):
        self.title = title
        self.project_id = project_id
        self.user_id = user_id
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def display_tasks(self):
        return self.tasks
