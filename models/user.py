
class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def display_projects(self):
        return self.projects
