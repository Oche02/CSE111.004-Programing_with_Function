"""Look up, list, and randomly select student records from students.csv.

Each dictionary key is a student ID, and each value is that student's CSV row.
"""

# csv reads the comma-separated student data.
# random selects a student for the random-student menu option.
# Path locates students.csv beside this Python file.
import csv
import random
from pathlib import Path


def read_dictionary(filename, key_column_index):
    """Read a CSV file into a dictionary keyed by one of its columns.

    Parameters
        filename: path to the CSV file to read
        key_column_index: which column to use for dictionary keys
    Returns: a dictionary whose values are complete CSV rows
    """
    # Store each CSV row under its selected key (the student ID).
    dictionary = {}

    # utf-8-sig also handles a possible byte-order mark at the start of the CSV.
    with open(filename, "rt", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.reader(csv_file)

        # The first row contains column labels, not student data.
        next(reader, None)

        for items in reader:
            # Ignore blank lines so they are not treated as student records.
            if not items:
                continue

            # Use the requested column as the dictionary key.
            key = items[key_column_index]
            dictionary[key] = items

    return dictionary


def main():
    """Load student data and run the interactive menu until the user quits."""
    # Find the CSV beside this script so the program works from any folder.
    students_file = Path(__file__).with_name("students.csv")
    student_info = read_dictionary(students_file, 0)

    # Repeat the menu after each action; only the q option exits this loop.
    while True:
        print("\nStudent Information Menu")
        print("1. Search by student ID")
        print("2. List all students")
        print("3. Pick a random student")
        print("4. Search by name")
        print("q. Quit")
        choice = input("Choose an option: ").strip().lower().lstrip("\ufeff")

        if choice == "q":
            # Leave the menu loop when the user explicitly chooses to quit.
            print("Goodbye!")
            break
        elif choice == "1":
            student_id_input = input("Enter a student ID(xx_xxxx_xxx): ").strip()
            # Accept IDs entered with spaces or hyphens as separators.
            student_id_input = student_id_input.replace("-", "").replace(" ", "")
            student_id_input = student_id_input.lstrip("\ufeff")

            # Validate the ID length before checking whether it exists.
            if len(student_id_input) < 9:
                print("Invalid ID Number: too few digits")
            elif len(student_id_input) > 9:
                print("Invalid ID Number: too many digits")
            elif student_id_input in student_info:
                student = student_info[student_id_input]
                print(f"Name: {student[1]}")
            else:
                print("No such student.")
        elif choice == "2":
            # Print every student ID and name from the dictionary.
            for student_id, student in student_info.items():
                print(f"{student_id}: {student[1]}")
        elif choice == "3":
            # random.choice needs a sequence, so convert the rows to a list.
            student = random.choice(list(student_info.values()))
            print(f"Random student: {student[1]} (ID: {student[0]})")
        elif choice == "4":
            name_query = input("Enter all or part of a name: ").strip()
            # Avoid an empty search, which would otherwise match every name.
            if not name_query:
                print("Please enter a name to search.")
                continue

            # casefold makes the partial-name search ignore letter casing.
            matches = [
                student for student in student_info.values()
                if name_query.casefold() in student[1].casefold()
            ]
            if matches:
                # Show every match in case multiple students share the text.
                for student in matches:
                    print(f"{student[1]} (ID: {student[0]})")
            else:
                print(f"No students found matching '{name_query}'.")
        else:
            # Invalid choices return to the menu instead of ending the program.
            print("Invalid option. Choose 1, 2, 3, 4, or q.")


# Run main only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    main()
