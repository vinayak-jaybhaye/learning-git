import argparse
import json
from pathlib import Path

DB = Path("tasks.json")
VALID_PRIORITIES = ("low", "medium", "high")


def load_tasks():
    if DB.exists():
        return json.loads(DB.read_text())
    return []


def save_tasks(tasks):
    DB.write_text(json.dumps(tasks, indent=2))


def add_task(title):
    tasks = load_tasks()
    task_id = max((t["id"] for t in tasks), default=0) + 1

    tasks.append({
        "id": task_id,
        "title": title,
        "completed": False,
        "priority": "medium"
    })

    save_tasks(tasks)
    print("Task added")


def list_tasks():
    for task in load_tasks():
        status = "Done" if task["completed"] else "Pending"
        priority = task.get("priority", "medium")
        print(f'{task["id"]}. {task["title"]} [{status}] [Priority: {priority}]')


def set_task_priority(id, priority):
    if priority not in VALID_PRIORITIES:
        print("Invalid priority. Choose from: low, medium, high")
        return

    try:
        task_id = int(id)
    except (TypeError, ValueError):
        print("Invalid task ID")
        return

    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["priority"] = priority
            save_tasks(tasks)
            print("Task priority updated")
            return

    print("Task not found")

def mark_task_as_complete(id):
    try:
        task_id = int(id)
    except (TypeError, ValueError):
        print("Invalid task ID")
        return

    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task marked as complete")
            return

    print("Task not found")


def delete_task(id):
    try:
        task_id = int(id)
    except (TypeError, ValueError):
        print("Invalid task ID")
        return

    tasks = load_tasks()

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            del tasks[i]
            save_tasks(tasks)
            print("Task deleted")
            return

    print("Task not found")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["add", "list", "complete", "delete", "priority"])
    parser.add_argument("value", nargs="?")
    parser.add_argument("extra", nargs="?")
    args = parser.parse_args()

    if args.command == "add":
        if not args.value:
            parser.error("Task title is required")
        add_task(args.value)
    elif args.command == "list":
        list_tasks()
    elif args.command == "complete":
        if not args.value:
            parser.error("Task ID is required")
        mark_task_as_complete(args.value)
    elif args.command == "delete":
        if not args.value:
            parser.error("Task ID is required")
        delete_task(args.value)
    elif args.command == "priority":
        if not args.value:
            parser.error("Task ID is required")
        if not args.extra:
            parser.error("Priority is required")
        set_task_priority(args.value, args.extra)


if __name__ == "__main__":
    main()
