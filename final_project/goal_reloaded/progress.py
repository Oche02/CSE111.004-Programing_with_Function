
from datetime import datetime, timedelta


def calculate_progress(goal):
    """
    Calculates the percentage of completed tasks for a goal.

    Parameters:
        goal (dict): A dictionary containing goal information and tasks.

    Returns:
        float: The percentage of completed tasks.
        Returns 0 if the goal has no tasks.
    """

    tasks = goal["tasks"]

    if not tasks:
        return 0

    completed = sum(
        1 for task in tasks
        if task["completed"]
    )

    return (completed / len(tasks)) * 100


def check_deadlines(goals):
    """
    Identifies goals with upcoming or overdue deadlines.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        tuple: Two lists containing upcoming and overdue goals.
        Upcoming goals have deadlines within the next seven days.
        Overdue goals have deadlines earlier than today's date.
    """

    today = datetime.today().date()
    upcoming = []
    overdue = []

    for goal in goals:
        deadline = datetime.strptime(
            goal["deadline"], "%Y-%m-%d"
        ).date()

        progress = calculate_progress(goal)

        if progress == 100:
            continue

        if deadline < today:
            overdue.append(goal)

        elif deadline <= today + timedelta(days=7):
            upcoming.append(goal)

    return upcoming, overdue
