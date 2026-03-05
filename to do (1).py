import os

# ---------- TASK FUNCTIONS ----------

def show_tasks(tasks):
    if not tasks:
        print("📭 No tasks available")
    else:
        print("\n📋 Your Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def add_task(tasks, new_task):
    tasks.append(new_task)
    print("✅ Task added successfully")


def update_task(tasks, index, updated_task):
    if 1 <= index <= len(tasks):
        tasks[index - 1] = updated_task
        print("✏️ Task updated successfully")
    else:
        print("❌ Invalid task number")


def delete_task(tasks, index):
    if 1 <= index <= len(tasks):
        removed = tasks.pop(index - 1)
        print(f"🗑️ Task '{removed}' deleted")
    else:
        print("❌ Invalid task number")


def save_tasks_to_file(file_path, tasks):
    with open(file_path, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def load_tasks_from_file(file_path):
    if os.path.exists(file_path):
        with open(file_path, "r") as file:
            return file.read().splitlines()
    return []


# ---------- MAIN UI ----------

def main():
    file_path = "todo.txt"
    tasks = load_tasks_from_file(file_path)

    while True:
        print("\n===== 📝 TO-DO LIST MENU =====")
        print("1. Show Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Update Task")
        print("5. Save & Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            new_task = input("Enter new task: ")
            add_task(tasks, new_task)

        elif choice == "3":
            show_tasks(tasks)
            index = int(input("Enter task number to delete: "))
            delete_task(tasks, index)

        elif choice == "4":
            show_tasks(tasks)
            index = int(input("Enter task number to update: "))
            updated_task = input("Enter updated task: ")
            update_task(tasks, index, updated_task)

        elif choice == "5":
            save_tasks_to_file(file_path, tasks)
            print("💾 Tasks saved. Exiting...")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
