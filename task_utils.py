from datetime import datetime

try:
    from .validation import (
        validate_task_title,
        validate_task_description,
        validate_due_date,
    )
except ImportError:
    from validation import (
        validate_task_title,
        validate_task_description,
        validate_due_date,
    )

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        return False
    if not validate_task_description(description):
        return False
    if not validate_due_date(due_date):
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")
    return True


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print("Error: Invalid task index.")
        return False
    if tasks[index]["completed"]:
        print("Error: Task is already marked as complete.")
        return False

    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending = [(i, task) for i, task in enumerate(tasks) if not task["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    for i, task in pending:
        print(f"{i + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        progress = 0.0
    else:
        completed = sum(1 for task in tasks if task["completed"])
        progress = completed / len(tasks) * 100
    return progress