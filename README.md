# project-management-cli

# Python Project Management CLI Tool

## Project Description

This is a Python command-line application
that helps administrators manage users,
projects and tasks.

## Features

- Create and list users.
- Create and update projects.
- Assign projects to users.
- Create and update tasks.
- Mark tasks as complete.
- Assign contributors to tasks.
- Store information using JSON.
- Search projects by user.

## Technologies

- Python 3.10+
- Rich
- Argparse
- JSON
- Pytest

## Installation

Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

Install dependencies:

pip install pipenv
pipenv install
pipenv install --dev pytest

## Running the application

Add a user:

pipenv run python main.py add-user --name "Alex"

List users:

pipenv run python main.py list-users

Add a project:

pipenv run python main.py add-project --user "Alex" --title "Website"

List projects:

pipenv run python main.py list-projects --user "Alex"

Add a task:

pipenv run python main.py add-task --project "Website" --title "Create homepage"

List tasks:

pipenv run python main.py list-tasks --project "Website"

Complete a task:

pipenv run python main.py complete-task --task-id 1

## Testing

Run:

pipenv run pytest -v

## Data Storage

The application uses JSON to save users,
projects and tasks in data/database.json.
