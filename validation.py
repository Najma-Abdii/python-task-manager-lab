from datetime import datetime


def validate_task_title(title):
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    return title


def validate_task_description(description):
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    return description


def validate_due_date(due_date):
    if isinstance(due_date, datetime):
        return due_date

    if not isinstance(due_date, str) or not due_date.strip():
        raise ValueError("Due date must be a valid date.")

    due_date = due_date.strip()
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must use YYYY-MM-DD format.")

    return due_date
