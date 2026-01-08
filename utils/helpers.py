# utils/helpers.py
# Prints tasks in table format

def print_table(tasks):
    if not tasks:
        print("No tasks found.")
        return

    print("\nID  | Title                 | Status    | Priority | Due Date")
    print("-" * 65)

    for task in tasks:
        status = "Done" if task.completed else "Pending"
        due = task.due_date if task.due_date else "-"
        print(f"{task.task_id:<3} | {task.title:<20} | {status:<9} | {task.priority:<8} | {due}")

    print()
