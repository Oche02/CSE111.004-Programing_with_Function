
import json
import os


DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "goals.json")


def save_goals(goals):
    """
    Saves all goal information to a JSON file.

    Parameters:
        goals (list): A list containing goal dictionaries.

    Returns:
        bool: True if the information was saved successfully,
        otherwise False.
    """

    os.makedirs(DATA_FOLDER, exist_ok=True)

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(goals, file, indent=4)

        return True

    except (OSError, TypeError):
        return False


def load_goals():
    """
    Loads previously saved goal information from a JSON file.

    Returns:
        list: A list of saved goal dictionaries.
        Returns an empty list if the file does not exist
        or cannot be read.
    """

    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        return []
