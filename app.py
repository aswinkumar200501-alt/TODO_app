import json
import os

FILE = "tasks.json"


# LOAD TASKS
def load_tasks():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# SAVE TASKS
def save_tasks():
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)


tasks = load_tasks()


# WELCOME MESSAGE
def welcome():
    print("\n" + "=" * 40)
    print("       WELCOME TO TODO APP")
    print("=" * 40)
    print(" Organize Your Tasks, Achieve More!")
    print("      Have a Productive Day!")
    print("=" * 40)


# ADD TASK
def add_task():
    name = input("Enter task name: ")
    description = input("Enter description: ")

    task = {
        "id": len(tasks) + 1,
        "name": name,
        "description": description,
        "status": "pending"
        }

    tasks.append(task)
    save_tasks()
    print("Task added successfully!")


# VIEW TASKS
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\n===== YOUR TASKS =====")
    for task in tasks:
        print(task)


# UPDATE TASK
def update_task():
    view_tasks()

    try:
        task_id = int(input("Enter task ID to update: "))
    except ValueError:
        print("Invalid ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["name"] = input("New task name: ")
            task["description"] = input("New description: ")
            save_tasks()
            print("Task updated!")
            return

    print("Task not found")


# DELETE TASK
def delete_task():
    view_tasks()

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Invalid ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks()
            print("Task deleted!")
            return

    print("Task not found")


# UPDATE STATUS
def update_status():
    view_tasks()

    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        print("Invalid ID")
        return

    for task in tasks:
        if task["id"] == task_id:
            status = input(
                "confirm status (Completed/Pending): "
            ).strip().title()

            if status in ["Completed", "Pending"]:
                task["status"] = status
                save_tasks()
                print("Status updated!")
            else:
                print("Invalid status")
            return

    print("Task not found")


# SEARCH TASK
def search_task():
    name = input("Enter task name to search: ").lower()

    found = False

    for task in tasks:
        if name in task["name"].lower():
            print(task)
            found = True

    if not found:
        print("Task not found")


# MAIN PROGRAM
welcome()

while True:
    print("\n===== TODO APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Update Task Status")
    print("6. Search Task")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        update_status()

    elif choice == "6":
        search_task()

    elif choice == "7":
        print("Thank you for using TODO App!")
        print("Stay productive!")
        break

    else:
        print("Invalid choice")