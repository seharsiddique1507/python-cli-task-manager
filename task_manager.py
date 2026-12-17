"""Interactive command-line task manager."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")

# The list and ID counter are shared by the application's menu functions.
tasks = []
next_task_id = 1


def prompt_non_empty(message):
    """Ask until the user enters non-empty text."""
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def choose_from_options(message, options):
    """Return a validated, consistently title-cased option."""
    while True:
        print(message)
        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")
        choice = input("Enter your choice: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return options[int(choice) - 1].title()
        match = next((item for item in options if choice.casefold() == item.casefold()), None)
        if match:
            return match
        print("Invalid selection. Please choose one of the listed options.")


def find_task(task_id):
    """Find a task by its numeric ID; return None when it does not exist."""
    return next((task for task in tasks if task["id"] == task_id), None)


def display_task(task):
    """Print all required details for one task."""
    print("-" * 50)
    print(f"Task ID:     {task['id']}")
    print(f"Title:       {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Category:    {task['category']}")
    print(f"Status:      {task['status']}")
    print("-" * 50)


def add_task():
    """Collect and append a new task with a unique ID and Pending status."""
    global next_task_id
    print("\n--- Add a New Task ---")
    title = prompt_non_empty("Task title: ")
    description = prompt_non_empty("Task description: ")
    category = choose_from_options("Select a category:", CATEGORIES)
    task = {"id": next_task_id, "title": title, "description": description,
            "category": category, "status": "Pending"}
    tasks.append(task)
    print(f"Task added successfully. Your task ID is {next_task_id}.")
    next_task_id += 1


def display_all_tasks():
    print("\n--- All Tasks ---")
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        display_task(task)


def search_task():
    print("\n--- Search for a Task ---")
    query = input("Enter task ID or title: ").strip()
    if not query:
        print("Search input cannot be empty.")
        return
    matches = []
    if query.isdigit():
        task = find_task(int(query))
        if task:
            matches.append(task)
    else:
        matches = [task for task in tasks if query.casefold() in task["title"].casefold()]
    if matches:
        for task in matches:
            display_task(task)
    else:
        print("Task not found.")


def update_task_status():
    print("\n--- Update Task Status ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit() or int(raw_id) <= 0:
        print("Invalid task ID. Enter a positive numeric ID.")
        return
    task = find_task(int(raw_id))
    if task is None:
        print("Task ID not found.")
        return
    task["status"] = choose_from_options("Select the new status:", STATUSES)
    print(f"Task {task['id']} status updated to {task['status']}.")


def delete_task():
    print("\n--- Delete a Task ---")
    raw_id = input("Enter task ID: ").strip()
    if not raw_id.isdigit() or int(raw_id) <= 0:
        print("Invalid task ID. Enter a positive numeric ID.")
        return
    task = find_task(int(raw_id))
    if task is None:
        print("Task ID not found. No task was deleted.")
        return
    tasks.remove(task)
    print(f"Task {raw_id} deleted successfully.")


def display_tasks_by_category():
    print("\n--- Tasks by Category ---")
    category = choose_from_options("Select a category:", CATEGORIES)
    matching_tasks = [task for task in tasks if task["category"] == category]
    if not matching_tasks:
        print(f"No tasks found in the {category} category.")
        return
    for task in matching_tasks:
        display_task(task)


def count_tasks():
    total = len(tasks)
    completed = sum(1 for task in tasks if task["status"] == "Completed")
    pending = sum(1 for task in tasks if task["status"] == "Pending")
    print("\n--- Task Counts ---")
    print(f"Total tasks:     {total}")
    print(f"Pending tasks:   {pending}")
    print(f"Completed tasks: {completed}")


def display_menu():
    print("\n========== CLI TASK MANAGER ==========")
    options = ("Add a New Task", "Display All Tasks", "Search for a Task",
               "Update Task Status", "Delete a Task", "Display Tasks by Category",
               "Count Tasks", "Exit")
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
    print("=" * 38)


def main():
    """Run the menu until the user chooses Exit."""
    actions = {"1": add_task, "2": display_all_tasks, "3": search_task,
               "4": update_task_status, "5": delete_task,
               "6": display_tasks_by_category, "7": count_tasks}
    while True:
        display_menu()
        choice = input("Enter your choice (1-8): ").strip()
        if choice == "8":
            print("Thank you for using the CLI Task Manager. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid menu choice. Please enter a number from 1 to 8.")


if __name__ == "__main__":
    main()
