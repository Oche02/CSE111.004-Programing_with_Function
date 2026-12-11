
from datetime import datetime


def validate_goal(title, description, category, priority, deadline):
    """
    Validates the information provided for a new goal.

    Parameters:
        title (str): The title of the goal.
        description (str): A description of the goal.
        category (str): The category of the goal.
        priority (str): The priority level of the goal.
        deadline (str): The goal deadline in YYYY-MM-DD format.

    Returns:
        bool: True if all information is valid, otherwise False.
    """

    if not title.strip():
        return False

    if not description.strip():
        return False

    if not category.strip():
        return False

    if priority.lower() not in ["low", "medium", "high"]:
        return False

    try:
        deadline_date = datetime.strptime(deadline, "%Y-%m-%d").date()

        if deadline_date < datetime.today().date():
            return False

    except ValueError:
        return False

    return True


def create_goal(title, description, category, priority, deadline, goal_id):
    """
    Creates and returns a new goal dictionary.

    Parameters:
        title (str): The title of the goal.
        description (str): A description of the goal.
        category (str): The category of the goal.
        priority (str): The priority level of the goal.
        deadline (str): The goal deadline.
        goal_id (int): A unique identifier for the goal.

    Returns:
        dict or None: The new goal dictionary if valid,
        otherwise None.
    """

    if not validate_goal(title, description, category, priority, deadline):
        return None

    return {
        "id": goal_id,
        "title": title.strip(),
        "description": description.strip(),
        "category": category.strip(),
        "priority": priority.capitalize(),
        "deadline": deadline,
        "tasks": []
    }


def find_goal(goals, goal_id):
    """
    Searches for a goal using its unique identifier.

    Parameters:
        goals (list): A list containing goal dictionaries.
        goal_id (int): The identifier of the goal to find.

    Returns:
        dict or None: The matching goal if found,
        otherwise None.
    """

    for goal in goals:
        if goal["id"] == goal_id:
            return goal

    return None


def delete_goal(goals, goal_id):
    """
    Removes a goal from the list using its unique identifier.

    Parameters:
        goals (list): A list containing goal dictionaries.
        goal_id (int): The identifier of the goal to remove.

    Returns:
        list: A new list without the selected goal.
    """

    return [
        goal for goal in goals
        if goal["id"] != goal_id
    ]


def generate_goal_id(goals):
    """
    Generates a unique identifier for a new goal.

    Parameters:
        goals (list): A list of existing goal dictionaries.

    Returns:
        int: The next available goal identifier.
    """

    if not goals:
        return 1

    return max(goal["id"] for goal in goals) + 1
