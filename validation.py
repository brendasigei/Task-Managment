from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        print("Error: Title cannot be empty.")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        print("Error: Description cannot be empty.")
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str) or not due_date.strip():
        print("Error: Due date cannot be empty.")
        return False
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except ValueError:
        print("Error: Due date must be a real date in YYYY-MM-DD format (e.g. 2024-06-26).")
        return False
    return True