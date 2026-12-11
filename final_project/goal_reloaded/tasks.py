
def add_task(goal, task_title):
    """
    Creates and adds a new task to an existing goal.

    Parameters:
        goal (dict): The goal dictionary receiving the task.
        task_title (str): The description of the new task.

    Returns:
        bool: True if the task was added successfully,
        otherwise False.
    """

    if not task_title.strip():
        return False

    task_id = max(
        (task["id"] for task in goal["tasks"]),
        default=0
    ) + 1

    task = {
        "id": task_id,
        "title": task_title.strip(),
        "completed": False
    }

    goal["tasks"].append(task)

    return True


def update_task_status(goal, task_id, completed):
    """
    Updates the completion status of a task.

    Parameters:
        goal (dict): The goal containing the task.
        task_id (int): The identifier of the task.
        completed (bool): The new completion status.

    Returns:
        bool: True if the task was found and updated,
        otherwise False.
    """

    for task in goal["tasks"]:
        if task["id"] == task_id:
            task["completed"] = completed
            return True

    return False


def get_goal_tasks(goal):
    """
    Retrieves all tasks belonging to a particular goal.

    Parameters:
        goal (dict): The goal containing the tasks.

    Returns:
        list: A list of tasks belonging to the goal.
    """

    return goal["tasks"]


def count_completed_tasks(goal):
    """
    Counts the number of completed tasks in a goal.

    Parameters:
        goal (dict): The goal containing the tasks.

    Returns:
        int: The total number of completed tasks.
    """

    return sum(
        1 for task in goal["tasks"]
        if task["completed"]
    )
