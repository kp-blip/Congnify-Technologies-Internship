
tasks = []


def add_task():
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()

    if not title:
        print("Task title cannot be empty!")
        return

    description = input("Enter task description: ").strip()

    task = {
        "title": title,
        "description": description,
        "status": "Pending"
    }

    tasks.append(task)
    print("Task added successfully!")


def view_tasks():
    print("\n--- Task List ---")

    if not tasks:
        print("No tasks available.")
        return

    for index, task in enumerate(tasks, start=1):
        print(f"\nTask ID: {index}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Status: {task['status']}")


def update_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_id = int(input("\nEnter Task ID to update: "))

        if 1 <= task_id <= len(tasks):
            task = tasks[task_id - 1]

            new_title = input("Enter new title (leave blank to keep current): ").strip()
            new_description = input("Enter new description (leave blank to keep current): ").strip()

            if new_title:
                task["title"] = new_title

            if new_description:
                task["description"] = new_description

            print("\n1. Pending")
            print("2. In Progress")
            print("3. Completed")

            choice = input("Select new status (1-3, blank to keep current): ").strip()

            statuses = {
                "1": "Pending",
                "2": "In Progress",
                "3": "Completed"
            }

            if choice in statuses:
                task["status"] = statuses[choice]
            elif choice:
                print("Invalid status. Existing status kept.")

            print("Task updated successfully!")

        else:
            print("Invalid Task ID!")

    except ValueError:
        print("Please enter a valid numeric Task ID.")


def delete_task():
    view_tasks()

    if not tasks:
        return

    try:
        task_id = int(input("\nEnter Task ID to delete: "))

        if 1 <= task_id <= len(tasks):
            deleted_task = tasks.pop(task_id - 1)
            print(f"Task '{deleted_task['title']}' deleted successfully!")
        else:
            print("Invalid Task ID!")

    except ValueError:
        print("Please enter a valid numeric Task ID.")


def main():
    while True:
        print("\n================================")
        print("       TASK MANAGEMENT APP")
        print("================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("\nThank you for using Task Management App!")
            break
        else:
            print("Invalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    main()
