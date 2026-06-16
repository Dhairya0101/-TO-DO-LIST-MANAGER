from pathlib import Path

DATA_FILE = Path(__file__).parent / "tasks.txt"

print("---- TO-DO List Manager ----")

def get_next_serial_number():
    """Get the next serial number for a task"""
    if not DATA_FILE.exists():
        return 1
    
    task_count = 0
    with DATA_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line and "|" in line:
                task_count += 1
    return task_count + 1

def save_task(name, priority, time):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    serial_number = get_next_serial_number()
    with DATA_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{serial_number}. {name} | {priority} | {time}\n")  


def load_tasks():
    if not DATA_FILE.exists():
        return []
    tasks = []
    with DATA_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            # Remove serial number prefix (e.g., "1. ")
            if ". " in line:
                line = line.split(". ", 1)[1]
            
            parts = [part.strip() for part in line.split("|")]
            if len(parts) >= 3:
                tasks.append({"name": parts[0], "priority": parts[1], "time": parts[2]})
    return tasks


def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks saved yet.")
        return

    print("\nSaved Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. Name: {task['name']}")
        print(f"   Priority: {task['priority']}")
        print(f"   Time: {task['time']}")
        print("---")


def main():
    while True:
        print("\nSelect an option:")
        print("1. Add a task")
        print("2. View saved tasks")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")
        if choice == "1":
            name = input("Enter task name: ")
            priority = input("Enter task priority (High, Medium, Low): ")
            time = input("Enter time for the task: ")
            save_task(name, priority, time)
            print("Task saved to tasks.txt")
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Please enter a valid option 1, 2, or 3.")


if __name__ == "__main__":
    main()