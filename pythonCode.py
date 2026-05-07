
tasks=[]
def add_task():
    task = input("Enter a new task: ").strip()
    if task:
        tasks.append(task)
        print("Task added!")
    else:
        print("Empty task not added!")


def show_all_tasks():
    print("\n All Tasks ")
    if not tasks:
        print("No tasks yet:)")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")


def show_completed_tasks():
    print("\nCompleted Tasks ")
    completed = [task for task in tasks if task.startswith("✔ ")]
    if not completed:
        print("No completed tasks!")
    else:
        for i, task in enumerate(completed, 1):
            print(f"{i}. {task}")


def show_remaining_tasks():
    print("\n Remaining Tasks ")
    remaining = [task for task in tasks if not task.startswith("✔ ")]
    if not remaining:
        print("No remaining tasks!")
    else:
        for i, task in enumerate(remaining, 1):
            print(f"{i}. {task}")


def complete_task():
    show_remaining_tasks()
    try:
        choice = int(input("\nSelect task number to complete: "))
        real_index = [i for i, t in enumerate(tasks) if not t.startswith("✔ ")][choice - 1]
        tasks[real_index] = "✔ " + tasks[real_index]
        print("Task marked complete!")
    except:
        print("Invalid choice;)")


def delete_task():
    show_all_tasks()
    try:
        choice = int(input("\nSelect task number to delete: "))
        tasks.pop(choice - 1)
        print("Task deleted!")
    except:
        print("Invalid choice!")

while True:
        print(""" Welcome to our TO-DO APP MENU 
        1. Add Task
        2. Show All Tasks
        3. Show Completed Tasks
        4. Show Remaining Tasks
        5. Complete a Task
        6. Delete a Task
        7. Exit""")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
          add_task()
        elif choice == "2":
          show_all_tasks()
        elif choice == "3":
          show_completed_tasks()
        elif choice == "4":
          show_remaining_tasks()
        elif choice == "5":
           complete_task()
        elif choice == "6":
           delete_task()
           
        elif choice == "7":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option, try again.")
