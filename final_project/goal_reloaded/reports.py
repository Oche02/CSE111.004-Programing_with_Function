
from progress import calculate_progress


def generate_report(goals):
    """
    Generates a summary of goal and task achievements.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        dict: A report containing total goals, completed goals,
        ongoing goals, total tasks, and completed tasks.
    """

    total_goals = len(goals)
    completed_goals = 0
    ongoing_goals = 0
    total_tasks = 0
    completed_tasks = 0

    for goal in goals:
        progress = calculate_progress(goal)

        if progress == 100:
            completed_goals += 1
        else:
            ongoing_goals += 1

        total_tasks += len(goal["tasks"])

        completed_tasks += sum(
            1 for task in goal["tasks"]
            if task["completed"]
        )

    return {
        "total_goals": total_goals,
        "completed_goals": completed_goals,
        "ongoing_goals": ongoing_goals,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks
    }
