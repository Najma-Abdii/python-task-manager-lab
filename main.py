# Import functions from the task utilities module
import task_utils

add_task = task_utils.add_task
mark_task_as_complete = task_utils.mark_task_as_complete
view_pending_tasks = task_utils.view_pending_tasks
calculate_progress = task_utils.calculate_progress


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
