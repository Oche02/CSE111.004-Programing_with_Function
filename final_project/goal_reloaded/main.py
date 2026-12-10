
# Goal Reloaded
# Personal Goal Management System

def display_welcome():
    """Display the application welcome message."""

    print("=" * 40)
    print("          GOAL RELOADED")
    print("   PERSONAL GOAL MANAGEMENT SYSTEM")
    print("=" * 40)

    print("Welcome! Let's organize your goals.")


def display_menu():
    """Display the main application menu."""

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


def main():
    """Control the main application."""

    display_welcome()

    display_menu()


if __name__ == "__main__":
    main()
