from models.user import User
from models.project import Project
from models.task import Task

import argparse
from rich.console import Console
from rich.table import Table

from utils.storage import load_data, save_data

console = Console()


def next_id(items):
    return max([item["id"] for item in items], default=0) + 1


def load():
    """Load data and make sure every expected key exists."""
    data = load_data()
    data.setdefault("users", [])
    data.setdefault("projects", [])
    data.setdefault("tasks", [])
    return data


def find_user(data, name):
    return next(
        (u for u in data["users"] if u["name"].lower() == name.lower()),
        None,
    )


def find_project(data, title):
    return next(
        (p for p in data["projects"] if p["title"].lower() == title.lower()),
        None,
    )


def add_user(args):
    data = load()

    if find_user(data, args.name):
        console.print("User already exists!", style="red")
        return

    user = User(args.name, next_id(data["users"]))
    data["users"].append(user.to_dict())
    save_data(data)

    console.print(f"User {args.name} added successfully!", style="green")


def list_users(args):
    data = load()

    table = Table(title="Registered Users")
    table.add_column("ID")
    table.add_column("Name")

    for user in data["users"]:
        table.add_row(str(user["id"]), user["name"])

    console.print(table)


def add_project(args):
    data = load()

    user = find_user(data, args.user)
    if user is None:
        console.print("User not found!", style="red")
        return

    if find_project(data, args.title):
        console.print("Project already exists!", style="red")
        return

    project = Project(
        args.title,
        next_id(data["projects"]),
        user["id"],
    )

    project_dict = project.to_dict()
    project_dict.setdefault("tasks", [])
    data["projects"].append(project_dict)
    save_data(data)  # FIX: this line was missing

    console.print("Project added successfully!", style="green")


def list_projects(args):
    data = load()

    user = find_user(data, args.user)
    if user is None:
        console.print("User not found!", style="red")
        return

    table = Table(title=f"{user['name']}'s Projects")
    table.add_column("ID")
    table.add_column("Project")

    for project in data["projects"]:
        if project["user_id"] == user["id"]:
            table.add_row(str(project["id"]), project["title"])

    console.print(table)


def add_task(args):
    data = load()

    project = find_project(data, args.project)
    if project is None:
        console.print("Project not found!", style="red")
        return

    task = Task(
        args.title,
        next_id(data["tasks"]),
        project["id"],
    )

    task_dict = task.to_dict()
    data["tasks"].append(task_dict)
    project.setdefault("tasks", []).append(task_dict["id"])
    save_data(data)

    console.print(
        f"Task added successfully! (ID: {task_dict['id']})", style="green"
    )


def list_tasks(args):
    data = load()

    project = find_project(data, args.project)
    if project is None:
        console.print("Project not found!", style="red")
        return

    table = Table(title=f"Tasks: {project['title']}")
    table.add_column("ID")
    table.add_column("Task")
    table.add_column("Status")

    for task in data["tasks"]:
        if task["project_id"] == project["id"]:
            status = "Complete" if task["completed"] else "Pending"
            table.add_row(str(task["id"]), task["title"], status)

    console.print(table)


def complete_task(args):
    data = load()

    task = next((t for t in data["tasks"] if t["id"] == args.task_id), None)
    if task is None:
        console.print("Task not found!", style="red")
        return

    task["completed"] = True
    save_data(data)

    console.print("Task completed successfully!", style="green")


def add_contributor(args):
    data = load()

    task = next((t for t in data["tasks"] if t["id"] == args.task_id), None)
    user = next((u for u in data["users"] if u["id"] == args.user_id), None)

    if task is None or user is None:
        console.print("Task or user not found!", style="red")
        return

    task.setdefault("contributors", [])
    if args.user_id in task["contributors"]:
        console.print("User is already a contributor!", style="yellow")
        return

    task["contributors"].append(args.user_id)
    save_data(data)

    console.print("Contributor assigned successfully!", style="green")


def update_project(args):
    data = load()

    project = find_project(data, args.project)
    if project is None:
        console.print("Project not found!", style="red")
        return

    project["title"] = args.title
    save_data(data)

    console.print("Project updated successfully!", style="green")


def update_task(args):
    data = load()

    task = next((t for t in data["tasks"] if t["id"] == args.task_id), None)
    if task is None:
        console.print("Task not found!", style="red")
        return

    task["title"] = args.title
    save_data(data)

    console.print("Task updated successfully!", style="green")


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Add user
    p = subparsers.add_parser("add-user", help="Create a user")
    p.add_argument("--name", required=True)
    p.set_defaults(func=add_user)

    # List users
    p = subparsers.add_parser("list-users", help="List all users")
    p.set_defaults(func=list_users)

    # Add project
    p = subparsers.add_parser("add-project", help="Add a project to a user")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=add_project)

    # List projects
    p = subparsers.add_parser("list-projects", help="List a user's projects")
    p.add_argument("--user", required=True)
    p.set_defaults(func=list_projects)

    # Update project
    p = subparsers.add_parser("update-project", help="Rename a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=update_project)

    # Add task
    p = subparsers.add_parser("add-task", help="Add a task to a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=add_task)

    # List tasks
    p = subparsers.add_parser("list-tasks", help="List a project's tasks")
    p.add_argument("--project", required=True)
    p.set_defaults(func=list_tasks)

    # Complete task
    p = subparsers.add_parser("complete-task", help="Mark a task complete")
    p.add_argument("--task-id", type=int, required=True)
    p.set_defaults(func=complete_task)

    # Add contributor
    p = subparsers.add_parser("add-contributor", help="Assign a user to a task")
    p.add_argument("--task-id", type=int, required=True)
    p.add_argument("--user-id", type=int, required=True)
    p.set_defaults(func=add_contributor)

    # Update task
    p = subparsers.add_parser("update-task", help="Rename a task")
    p.add_argument("--task-id", type=int, required=True)
    p.add_argument("--title", required=True)
    p.set_defaults(func=update_task)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()