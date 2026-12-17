"""Collect independent task data and print a progress analysis report."""

CATEGORIES = ("Study", "Work", "Personal", "Health")
STATUSES = ("Pending", "Completed")


def read_task_count():
    """Read a non-negative integer task count."""
    while True:
        raw_value = input("How many tasks would you like to analyze? ").strip()
        try:
            count = int(raw_value)
            if count < 0:
                print("Please enter zero or a positive whole number.")
            else:
                return count
        except ValueError:
            print("Invalid number. Please enter a whole number such as 0 or 3.")


def prompt_non_empty(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Task title cannot be empty. Please try again.")


def choose_from_options(message, options):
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


def collect_tasks(count):
    """Collect task records in a list of dictionaries."""
    collected_tasks = []
    for number in range(1, count + 1):
        print(f"\n--- Enter Details for Task {number} ---")
        title = prompt_non_empty("Task title: ")
        category = choose_from_options("Select a category:", CATEGORIES)
        status = choose_from_options("Select a status:", STATUSES)
        collected_tasks.append({"title": title, "category": category, "status": status})
    return collected_tasks


def generate_report(collected_tasks):
    """Print totals, category distribution, completion rate and task lists."""
    total = len(collected_tasks)
    completed_tasks = [task for task in collected_tasks if task["status"] == "Completed"]
    pending_tasks = [task for task in collected_tasks if task["status"] == "Pending"]
    completion_percentage = (len(completed_tasks) / total * 100) if total else 0.0

    print("\n" + "=" * 48)
    print("           TASK SUMMARY & PROGRESS REPORT")
    print("=" * 48)
    print(f"Total number of tasks:       {total}")
    print(f"Completed tasks:             {len(completed_tasks)}")
    print(f"Pending tasks:               {len(pending_tasks)}")
    print(f"Task completion percentage:  {completion_percentage:.1f}%")
    print("\nTasks in Each Category:")
    for category in CATEGORIES:
        category_count = sum(1 for task in collected_tasks if task["category"] == category)
        print(f"  {category:<10} {category_count}")

    print("\nPending Tasks:")
    if pending_tasks:
        for number, task in enumerate(pending_tasks, start=1):
            print(f"  {number}. {task['title']} ({task['category']})")
    else:
        print("  None")

    print("\nCompleted Tasks:")
    if completed_tasks:
        for number, task in enumerate(completed_tasks, start=1):
            print(f"  {number}. {task['title']} ({task['category']})")
    else:
        print("  None")
    print("=" * 48)


def main():
    print("========== TASK SUMMARY & PROGRESS ANALYZER ==========")
    count = read_task_count()
    collected_tasks = collect_tasks(count)
    generate_report(collected_tasks)


if __name__ == "__main__":
    main()
