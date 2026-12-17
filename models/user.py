
class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.projects = []

    def add_project(self, project_id):
        self.projects.append(project_id)

    def to_dict(self):
        return {
            "id": self.user_id,
            "name": self.name,
            "projects": self.projects
        }
