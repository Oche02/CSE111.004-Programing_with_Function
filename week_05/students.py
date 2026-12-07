"""
program:Student Information Lookup
This program reads the contents of a CSV file named students.csv into a compound dictionary.
author: Augustine Okpe Oche
"""

import csv
from pathlib import Path


def read_dictionary(filename, key_column_index):
    """Read the contents of a text file into a compound
    dictionary and return the dictionary.

    Parameters
        filename: the name of the text file to read
        key_column_index: the index of the column
            to use as the keys in the dictionary
    Return: a compound dictionary that contains
        the contents of the text file.
    """
    # Create an empty dictionary that will store
    # the contents of the text file.
    dictionary = {}

    # Open the text file for reading and store a reference
    # to the opened file in a variable named text_file.
    with open(filename, "rt", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.reader(csv_file)

        # Skip the header row; it is column names, not a student.
        next(reader, None)

        for items in reader:
            if not items:
                continue

            key = items[key_column_index]
            dictionary[key] = items

    return dictionary


def main():
    # Read the contents of a text file named
    # provinces.txt into a compound dictionary.
    students_file = Path(__file__).with_name("students.csv")
    student_info = read_dictionary(students_file, 0)

    while True:
        student_id_input = input(
            "Enter a student ID(xx_xxxx_xxx), or q to quit: "
        ).strip()

        if student_id_input.lower() == "q":
            print("Goodbye!")
            break

        # Remove any dashes or spaces from the input.
        student_id_input = student_id_input.replace("-", "").replace(" ", "")
        student_id_input = student_id_input.lstrip("\ufeff")

        if len(student_id_input) < 9:
            print("Invalid ID Number: too few digits")
            continue

        if len(student_id_input) > 9:
            print("Invalid ID Number: too many digits")
            continue

        if student_id_input in student_info:
            student = student_info[student_id_input]
            print(f"Name: {student[1]}")
        else:
            print("No such student.")


if __name__ == "__main__":
    main()
