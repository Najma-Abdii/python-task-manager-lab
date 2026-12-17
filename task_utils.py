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

# Define tasks list
tasks = []


def validate_title(title):
    try:
        validate_task_title(title)
        return True
    except (AttributeError, ValueError):
        return False


def validate_description(description):
    try:
        return isinstance(validate_task_description(description), str)
    except (AttributeError, ValueError):
        return False


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_title(title):
        print("Invalid title!")
        return False
    if not validate_description(description):
        print("Invalid description!")
        return False
    try:
        validate_due_date(due_date)
    except ValueError:
        print("Invalid due date!")
        return False

    tasks.append({
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    })
    print("Task added successfully!")
    return True


# Implement mark_task_as_complete function
def mark_task_as_complete(index, task_list=None):
    task_list = tasks if task_list is None else task_list
    if not isinstance(index, int) or index < 1 or index > len(task_list):
        print("Invalid task index!")
        return False

    task_list[index - 1]["completed"] = True
    print("Task marked as complete!")
    return True


# Implement view_pending_tasks function
def view_pending_tasks(task_list=None):
    task_list = tasks if task_list is None else task_list
    pending = [task for task in task_list if not task.get("completed", False)]
    for index, task in enumerate(pending):
        print(f"{index + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


# Implement calculate_progress function
def calculate_progress(task_list=None):
    task_list = tasks if task_list is None else task_list
    if not task_list:
        return 0
    completed = sum(1 for task in task_list if task.get("completed", False))
    return (completed / len(task_list)) * 100