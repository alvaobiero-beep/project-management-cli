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


def add_user(args):
    data = load_data()

    if any(user["name"].lower() == args.name.lower()
           for user in data["users"]):
        console.print("User already exists!", style="red")
        return

    user = {
        "id": next_id(data["users"]),
        "name": args.name
    }

    data["users"].append(user)
    save_data(data)

    console.print("User added successfully!", style="green")


def list_users(args):
    data = load_data()

    table = Table(title="Registered Users")
    table.add_column("ID")
    table.add_column("Name")

    for user in data["users"]:
        table.add_row(str(user["id"]), user["name"])

    console.print(table)


def add_project(args):
    data = load_data()

    user = next(
        (u for u in data["users"]
         if u["name"].lower() == args.user.lower()),
        None
    )

    if user is None:
        console.print("User not found!", style="red")
        return

    project = {
        "id": next_id(data["projects"]),
        "title": args.title,
        "user_id": user["id"],
        "tasks": []
    }

    data["projects"].append(project)
    save_data(data)

    console.print("Project added successfully!", style="green")


def list_projects(args):
    data = load_data()

    user = next(
        (u for u in data["users"]
         if u["name"].lower() == args.user.lower()),
        None
    )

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
    data = load_data()

    project = next(
        (p for p in data["projects"]
         if p["title"].lower() == args.project.lower()),
        None
    )

    if project is None:
        console.print("Project not found!", style="red")
        return

    task = {
        "id": next_id(data["tasks"]),
        "title": args.title,
        "project_id": project["id"],
        "completed": False,
        "contributors": []
    }

    data["tasks"].append(task)
    project["tasks"].append(task["id"])

    save_data(data)

    console.print("Task added successfully!", style="green")


def list_tasks(args):
    data = load_data()

    project = next(
        (p for p in data["projects"]
         if p["title"].lower() == args.project.lower()),
        None
    )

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
    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["id"] == args.task_id),
        None
    )

    if task is None:
        console.print("Task not found!", style="red")
        return

    task["completed"] = True
    save_data(data)

    console.print("Task completed successfully!", style="green")


def add_contributor(args):
    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["id"] == args.task_id),
        None
    )

    user = next(
        (u for u in data["users"] if u["id"] == args.user_id),
        None
    )

    if task is None or user is None:
        console.print("Task or user not found!", style="red")
        return

    if args.user_id not in task["contributors"]:
        task["contributors"].append(args.user_id)
        save_data(data)

    console.print("Contributor assigned successfully!", style="green")


def update_project(args):
    data = load_data()

    project = next(
        (p for p in data["projects"]
         if p["title"].lower() == args.project.lower()),
        None
    )

    if project is None:
        console.print("Project not found!", style="red")
        return

    project["title"] = args.title
    save_data(data)

    console.print("Project updated successfully!", style="green")


def update_task(args):
    data = load_data()

    task = next(
        (t for t in data["tasks"] if t["id"] == args.task_id),
        None
    )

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

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add user
    user_parser = subparsers.add_parser("add-user")
    user_parser.add_argument("--name", required=True)
    user_parser.set_defaults(func=add_user)

    # List users
    user_parser = subparsers.add_parser("list-users")
    user_parser.set_defaults(func=list_users)

    # Add project
    project_parser = subparsers.add_parser("add-project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.set_defaults(func=add_project)

    # List projects
    project_parser = subparsers.add_parser("list-projects")
    project_parser.add_argument("--user", required=True)
    project_parser.set_defaults(func=list_projects)

    # Update project
    project_parser = subparsers.add_parser("update-project")
    project_parser.add_argument("--project", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.set_defaults(func=update_project)

    # Add task
    task_parser = subparsers.add_parser("add-task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.set_defaults(func=add_task)

    # List tasks
    task_parser = subparsers.add_parser("list-tasks")
    task_parser.add_argument("--project", required=True)
    task_parser.set_defaults(func=list_tasks)

    # Complete task
    task_parser = subparsers.add_parser("complete-task")
    task_parser.add_argument("--task-id", type=int, required=True)
    task_parser.set_defaults(func=complete_task)

    # Add contributor
    task_parser = subparsers.add_parser("add-contributor")
    task_parser.add_argument("--task-id", type=int, required=True)
    task_parser.add_argument("--user-id", type=int, required=True)
    task_parser.set_defaults(func=add_contributor)

    # Update task
    task_parser = subparsers.add_parser("update-task")
    task_parser.add_argument("--task-id", type=int, required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.set_defaults(func=update_task)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
