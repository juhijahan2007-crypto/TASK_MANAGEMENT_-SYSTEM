import json

TASK_FILE = "tasks.json"

def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except:
        return []

def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task():
    tasks = load_tasks()
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    due = input("Enter due date (YYYY-MM-DD): ")

    task = {
        "title": title,
        "description": description,
        "due_date": due,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!\n")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.\n")
        return

    print("\n--- ALL TASKS ---")
    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t['title']} - {t['status']}")
        print(f"   Description: {t['description']}")
        print(f"   Due Date: {t['due_date']}\n")

def mark_completed():
    tasks = load_tasks()
    view_tasks()
    num = int(input("Enter task number to mark completed: "))
    if 1 <= num <= len(tasks):
        tasks[num - 1]["status"] = "Completed"
        save_tasks(tasks)
        print("Task marked completed!\n")
    else:
        print("Invalid number.\n")

def delete_task():
    tasks = load_tasks()
    view_tasks()
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        tasks.pop(num - 1)
        save_tasks(tasks)
        print("Task deleted!\n")
    else:
        print("Invalid number.\n")

def menu():
    while True:
        print("""
----- TASK MANAGEMENT SYSTEM -----
1. Add Task
2. View Tasks
3. Mark Task Completed
4. Delete Task
5. Exit
""")
        choice = input("Choose option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

menu()
