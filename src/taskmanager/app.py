from .tasks import (
    add_task,
    view_tasks,
    complete_task,
    delete_task,
)


def main():
    while True:
        print("\n===== Task Manager =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            task = input("Enter task: ").strip()

            if task:
                add_task(task)
            else:
                print("Task cannot be empty.")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            try:
                number = int(input("Enter task number: "))
                complete_task(number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            try:
                number = int(input("Enter task number: "))
                delete_task(number)
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Thank you for using Task Manager!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()