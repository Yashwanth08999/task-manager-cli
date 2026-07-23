from .storage import load_tasks, save_tasks


def add_task(task_name):
    tasks = load_tasks()

    task = {
        "title": task_name,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added successfully.")


def view_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\n----- Task List -----")

    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else "✗"
        print(f"{index}. {task['title']} [{status}]")


def complete_task(task_number):
    tasks = load_tasks()

    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    tasks[task_number - 1]["completed"] = True
    save_tasks(tasks)

    print("Task marked as completed.")


def delete_task(task_number):
    tasks = load_tasks()

    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    deleted = tasks.pop(task_number - 1)
    save_tasks(tasks)

    print(f"Deleted: {deleted['title']}")