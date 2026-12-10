def create_goal(title, description, category, priority, deadline, goal_id):
    """Create and return a new goal dictionary."""

    goal = {
        "id": goal_id,
        "title": title,
        "description": description,
        "category": category,
        "priority": priority,
        "deadline": deadline,
        "tasks": [],
    }

    return goal
