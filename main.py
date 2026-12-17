from datetime import datetime


tasks = []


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


def add_task(title, description, due_date):
    try:
        title = validate_task_title(title)
    except (AttributeError, ValueError):
        print("Invalid title!")
        return False
    try:
        description = validate_task_description(description)
    except (AttributeError, ValueError):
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


def mark_task_as_complete(index, task_list=None):
    task_list = tasks if task_list is None else task_list
    if not isinstance(index, int) or index < 1 or index > len(task_list):
        print("Invalid task index!")
        return False
    task_list[index - 1]["completed"] = True
    print("Task marked as complete!")
    return True


def view_pending_tasks(task_list=None):
    task_list = tasks if task_list is None else task_list
    pending = [task for task in task_list if not task.get("completed", False)]
    for index, task in enumerate(pending):
        print(f"{index + 1}. {task['title']} - {task['description']} (Due: {task['due_date']})")
    return pending


def calculate_progress(task_list=None):
    task_list = tasks if task_list is None else task_list
    if not task_list:
        return 0
    completed = sum(1 for task in task_list if task.get("completed", False))
    return (completed / len(task_list)) * 100


# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
        elif choice == "2":
            try:
                task_index = int(input("Enter task index: "))
            except ValueError:
                print("Invalid task index!")
                continue
            mark_task_as_complete(task_index)
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Progress: {calculate_progress():.2f}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
