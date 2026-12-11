
from goals import (
    create_goal,
    validate_goal,
    find_goal,
    delete_goal,
    generate_goal_id
)

from tasks import (
    add_task,
    update_task_status,
    get_goal_tasks,
    count_completed_tasks
)

from progress import calculate_progress, check_deadlines
from reports import generate_report
import storage


def test_create_goal():
    """
    Tests whether a new goal is created with the correct information.
    """

    goal = create_goal(
        "Learn Python",
        "Study Python programming",
        "Education",
        "High",
        "2027-01-30",
        1
    )

    assert goal is not None
    assert goal["title"] == "Learn Python"
    assert goal["tasks"] == []


def test_validate_goal():
    """
    Tests whether valid goal information passes validation.
    """

    assert validate_goal(
        "Learn Python",
        "Study programming",
        "Education",
        "High",
        "2027-01-30"
    )


def test_invalid_goal():
    """
    Tests whether invalid goal information is rejected.
    """

    assert not validate_goal(
        "",
        "Study programming",
        "Education",
        "High",
        "2027-01-30"
    )


def test_find_goal():
    """
    Tests whether a goal can be found using its unique ID.
    """

    goals = [
        {"id": 1, "title": "Learn Python"}
    ]

    assert find_goal(goals, 1) == goals[0]
    assert find_goal(goals, 2) is None


def test_delete_goal():
    """
    Tests whether the selected goal is removed from the goal list.
    """

    goals = [
        {"id": 1},
        {"id": 2}
    ]

    result = delete_goal(goals, 1)

    assert len(result) == 1
    assert result[0]["id"] == 2


def test_generate_goal_id():
    """
    Tests whether unique goal IDs are generated correctly.
    """

    assert generate_goal_id([]) == 1

    goals = [{"id": 1}, {"id": 2}]

    assert generate_goal_id(goals) == 3


def test_add_task():
    """
    Tests whether a new task can be added to a goal.
    """

    goal = {"id": 1, "tasks": []}

    assert add_task(goal, "Learn variables")
    assert len(goal["tasks"]) == 1


def test_update_task_status():
    """
    Tests whether a task's completion status can be updated.
    """

    goal = {
        "tasks": [
            {"id": 1, "title": "Learn loops", "completed": False}
        ]
    }

    assert update_task_status(goal, 1, True)
    assert goal["tasks"][0]["completed"] is True


def test_get_goal_tasks():
    """
    Tests whether all tasks belonging to a goal are retrieved.
    """

    goal = {
        "tasks": [{"id": 1}, {"id": 2}]
    }

    assert len(get_goal_tasks(goal)) == 2


def test_count_completed_tasks():
    """
    Tests whether completed tasks are counted correctly.
    """

    goal = {
        "tasks": [
            {"completed": True},
            {"completed": False},
            {"completed": True}
        ]
    }

    assert count_completed_tasks(goal) == 2


def test_calculate_progress():
    """
    Tests whether the percentage of completed tasks is accurate.
    """

    goal = {
        "tasks": [
            {"completed": True},
            {"completed": True},
            {"completed": False},
            {"completed": False}
        ]
    }

    assert calculate_progress(goal) == 50


def test_empty_goal_progress():
    """
    Tests whether a goal without tasks returns zero progress.
    """

    goal = {"tasks": []}

    assert calculate_progress(goal) == 0


def test_generate_report():
    """
    Tests whether the progress report contains accurate totals.
    """

    goals = [
        {
            "id": 1,
            "tasks": [
                {"completed": True},
                {"completed": True}
            ]
        },
        {
            "id": 2,
            "tasks": [
                {"completed": False}
            ]
        }
    ]

    report = generate_report(goals)

    assert report["total_goals"] == 2
    assert report["completed_goals"] == 1
    assert report["ongoing_goals"] == 1
    assert report["total_tasks"] == 3
    assert report["completed_tasks"] == 2


def test_check_deadlines():
    """
    Tests whether upcoming and overdue goals are identified correctly.
    """

    from datetime import date, timedelta

    upcoming_date = (
        date.today() + timedelta(days=3)
    ).isoformat()

    overdue_date = (
        date.today() - timedelta(days=3)
    ).isoformat()

    goals = [
        {
            "id": 1,
            "title": "Upcoming goal",
            "deadline": upcoming_date,
            "tasks": []
        },
        {
            "id": 2,
            "title": "Overdue goal",
            "deadline": overdue_date,
            "tasks": []
        }
    ]

    upcoming, overdue = check_deadlines(goals)

    assert len(upcoming) == 1
    assert len(overdue) == 1


def test_save_goals(tmp_path, monkeypatch):
    """
    Tests whether goals can be saved successfully to a JSON file.

    Uses a temporary directory to avoid modifying the actual project data.
    """

    monkeypatch.setattr(
        storage,
        "DATA_FOLDER",
        str(tmp_path)
    )

    monkeypatch.setattr(
        storage,
        "DATA_FILE",
        str(tmp_path / "goals.json")
    )

    goals = [{"id": 1, "title": "Learn Python", "tasks": []}]

    assert storage.save_goals(goals)


def test_load_goals(tmp_path, monkeypatch):
    """
    Tests whether previously saved goals can be retrieved from JSON.
    """

    monkeypatch.setattr(
        storage,
        "DATA_FOLDER",
        str(tmp_path)
    )

    monkeypatch.setattr(
        storage,
        "DATA_FILE",
        str(tmp_path / "goals.json")
    )

    goals = [{"id": 1, "title": "Learn Python", "tasks": []}]

    assert storage.save_goals(goals)

    loaded_goals = storage.load_goals()

    assert loaded_goals == goals
