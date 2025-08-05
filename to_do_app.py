  	
##FILENAME = "my_tasks.txt"

def read_tasks():
    try:
        with open(FILENAME, "r") as file:
            lines = file.readlines()
            tasks = [eval(line.strip()) for line in lines]
            return tasks
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILENAME, "w") as file:
        for task in tasks:
            file.write(str(task) + "\n")

def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. [{task['category']}] {task['title']} (Due: {task['due_date']})")

def add_task(tasks):
    title = input("Enter task title: ").strip()
    category = input("Enter category (e.g., Work, Personal): ").strip()
    due_date = input("Enter due date (YYYY-MM-DD): ").strip()

    from datetime import datetime
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return

    if title:
        task = {"title": title, "category": category or "General", "due_date": due_date}
        tasks.append(task)
        save_tasks(tasks)
        print("Task added.")
    else:
        print("Task title cannot be empty.")

def remove_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Enter the task number to remove: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Removed task: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

tasks = read_tasks()

while True:
    print("\n--- TO-DO LIST ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        view_tasks(tasks)
    elif choice == "2":
        add_task(tasks)
    elif choice == "3":
        remove_task(tasks)
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try 1-4.")

