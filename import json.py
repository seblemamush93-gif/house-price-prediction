import json

def display_menu():
    print("\n--- 📋 Personal Task Manager ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def main():
    tasks = load_tasks()
    while True:
        display_menu()
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            print("\n--- Your Tasks ---")
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")
        elif choice == '2':
            new_task = input("Enter the task: ")
            tasks.append(new_task)
            save_tasks(tasks)
            print("✅ Task added!")
        elif choice == '3':
            task_num = int(input("Enter task number to remove: "))
            if 0 < task_num <= len(tasks):
                tasks.pop(task_num - 1)
                save_tasks(tasks)
                print("🗑️ Task removed!")
        elif choice == '4':
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()