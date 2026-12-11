
from goals import (
    create_goal,
    find_goal,
    delete_goal,
    generate_goal_id
)

from tasks import (
    add_task,
    update_task_status,
    get_goal_tasks
)

from progress import (
    calculate_progress,
    check_deadlines
)

from reports import generate_report
from storage import save_goals, load_goals


def display_welcome():
    """
    Displays the welcome message and application title.

    Parameters:
        None

    Returns:
        None
    """

    print("=" * 45)
    print("              GOAL RELOADED")
    print("       PERSONAL GOAL MANAGEMENT SYSTEM")
    print("=" * 45)
    print("Welcome! Let's organize your goals.")


def display_menu():
    """
    Displays the main menu and available application options.

    Parameters:
        None

    Returns:
        None
    """

    print("\nMAIN MENU")
    print("1. Create a new goal")
    print("2. View all goals")
    print("3. Add tasks to a goal")
    print("4. View goal details")
    print("5. Update task status")
    print("6. View progress report")
    print("7. Check goal deadlines")
    print("8. Delete a goal")
    print("9. Exit")


def get_user_choice():
    """
    Requests the user's menu selection and converts it to an integer.

    Parameters:
        None

    Returns:
        int: The selected menu option.
        Returns 0 if the input is not a valid integer.
    """

    try:
        return int(input("\nEnter your choice: "))

    except ValueError:
        return 0


def create_new_goal(goals):
    """
    Collects goal information from the user and creates a new goal.

    Parameters:
        goals (list): The existing list of goals.

    Returns:
        None: Updates the goals list and saves it when successful.
    """

    print("\nCREATE A NEW GOAL")

    title = input("Goal title: ")
    description = input("Goal description: ")
    category = input("Category: ")
    priority = input("Priority (Low/Medium/High): ")
    deadline = input("Deadline (YYYY-MM-DD): ")

    goal_id = generate_goal_id(goals)

    goal = create_goal(
        title,
        description,
        category,
        priority,
        deadline,
        goal_id
    )

    if goal is None:
        print("Invalid goal information. Please try again.")
        return

    goals.append(goal)

    if save_goals(goals):
        print("Goal created successfully!")
    else:
        print("Goal created, but saving failed.")


def display_goals(goals):
    """
    Displays all goals and their current completion percentages.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        None
    """

    if not goals:
        print("\nNo goals have been created yet.")
        return

    print("\nYOUR GOALS")

    for goal in goals:
        progress = calculate_progress(goal)

        print(f"\nID: {goal['id']}")
        print(f"Title: {goal['title']}")
        print(f"Category: {goal['category']}")
        print(f"Priority: {goal['priority']}")
        print(f"Deadline: {goal['deadline']}")
        print(f"Progress: {progress:.1f}%")


def add_new_task(goals):
    """
    Allows the user to add a task to an existing goal.

    Parameters:
        goals (list): The existing list of goals.

    Returns:
        None
    """

    display_goals(goals)

    try:
        goal_id = int(input("\nEnter goal ID: "))

    except ValueError:
        print("Invalid goal ID.")
        return

    goal = find_goal(goals, goal_id)

    if goal is None:
        print("Goal not found.")
        return

    task_title = input("Enter task description: ")

    if add_task(goal, task_title):
        if save_goals(goals):
            print("Task added successfully!")
        else:
            print("Task added, but saving failed.")

    else:
        print("Task description cannot be empty.")


def display_goal_details(goals):
    """
    Displays the complete information and tasks of a selected goal.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        None
    """

    try:
        goal_id = int(input("\nEnter goal ID: "))

    except ValueError:
        print("Invalid goal ID.")
        return

    goal = find_goal(goals, goal_id)

    if goal is None:
        print("Goal not found.")
        return

    print(f"\nGOAL: {goal['title']}")
    print(f"Description: {goal['description']}")
    print(f"Category: {goal['category']}")
    print(f"Priority: {goal['priority']}")
    print(f"Deadline: {goal['deadline']}")
    print(f"Progress: {calculate_progress(goal):.1f}%")

    print("\nTASKS")

    tasks = get_goal_tasks(goal)

    if not tasks:
        print("No tasks have been added.")
        return

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"

        print(f"{task['id']}. {task['title']} - {status}")


def update_goal_task(goals):
    """
    Allows the user to change a task's completion status.

    Parameters:
        goals (list): The existing list of goals.

    Returns:
        None
    """

    try:
        goal_id = int(input("\nEnter goal ID: "))

    except ValueError:
        print("Invalid goal ID.")
        return

    goal = find_goal(goals, goal_id)

    if goal is None:
        print("Goal not found.")
        return

    if not goal["tasks"]:
        print("This goal has no tasks.")
        return

    for task in goal["tasks"]:
        status = "Completed" if task["completed"] else "Pending"

        print(f"{task['id']}. {task['title']} - {status}")

    try:
        task_id = int(input("Enter task ID: "))

    except ValueError:
        print("Invalid task ID.")
        return

    print("1. Mark as completed")
    print("2. Mark as pending")

    choice = input("Choose status: ")

    if choice not in ["1", "2"]:
        print("Invalid status selection.")
        return

    completed = choice == "1"

    if update_task_status(goal, task_id, completed):
        if save_goals(goals):
            print("Task status updated successfully!")
        else:
            print("Task updated, but saving failed.")

    else:
        print("Task not found.")


def display_progress_report(goals):
    """
    Displays a summary of goals and task completion.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        None
    """

    report = generate_report(goals)

    print("\nPROGRESS REPORT")
    print("-" * 30)

    print(f"Total goals: {report['total_goals']}")
    print(f"Completed goals: {report['completed_goals']}")
    print(f"Ongoing goals: {report['ongoing_goals']}")
    print(f"Total tasks: {report['total_tasks']}")
    print(f"Completed tasks: {report['completed_tasks']}")


def display_deadlines(goals):
    """
    Displays goals with upcoming or overdue deadlines.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        None
    """

    upcoming, overdue = check_deadlines(goals)

    print("\nUPCOMING DEADLINES (Next 7 Days)")

    if upcoming:
        for goal in upcoming:
            print(f"{goal['title']} - {goal['deadline']}")
    else:
        print("No upcoming deadlines.")

    print("\nOVERDUE GOALS")

    if overdue:
        for goal in overdue:
            print(f"{goal['title']} - {goal['deadline']}")
    else:
        print("No overdue goals.")


def remove_goal(goals):
    """
    Requests confirmation and deletes a selected goal.

    Parameters:
        goals (list): The existing list of goals.

    Returns:
        None
    """

    display_goals(goals)

    try:
        goal_id = int(input("\nEnter goal ID to delete: "))

    except ValueError:
        print("Invalid goal ID.")
        return

    goal = find_goal(goals, goal_id)

    if goal is None:
        print("Goal not found.")
        return

    confirmation = input(
        f"Delete '{goal['title']}'? (yes/no): "
    ).lower()

    if confirmation == "yes":
        updated_goals = delete_goal(goals, goal_id)
        goals[:] = updated_goals

        if save_goals(goals):
            print("Goal deleted successfully.")
        else:
            print("Goal deleted, but saving failed.")

    else:
        print("Deletion cancelled.")


def main():
    """
    Controls the entire Goal Reloaded application.

    Loads saved goals, displays the welcome message,
    manages the menu loop, and calls the appropriate
    functions based on the user's selection.

    Parameters:
        None

    Returns:
        None
    """

    goals = load_goals()

    display_welcome()

    while True:
        display_menu()

        choice = get_user_choice()

        if choice == 1:
            create_new_goal(goals)

        elif choice == 2:
            display_goals(goals)

        elif choice == 3:
            add_new_task(goals)

        elif choice == 4:
            display_goal_details(goals)

        elif choice == 5:
            update_goal_task(goals)

        elif choice == 6:
            display_progress_report(goals)

        elif choice == 7:
            display_deadlines(goals)

        elif choice == 8:
            remove_goal(goals)

        elif choice == 9:
            save_goals(goals)
            print("\nThank you for using Goal Reloaded!")
            break

        else:
            print("Invalid choice. Please select 1-9.")


if __name__ == "__main__":
    main()
