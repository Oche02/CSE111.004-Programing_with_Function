"""
program:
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
    with open(filename, "rt", newline="", encoding="utf-8-sig") as text_file:
        reader = csv.reader(text_file)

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

    # take the user input for the student ID
    student_id_input = input("Enter a student ID(xx_xxxx_xxx): ")

    # remove any dashes or spaces from the input
    student_id_input = student_id_input.strip().replace("-", "").replace(" ", "")
    student_id_input = student_id_input.lstrip("\ufeff")

    # retrieve the student information from the dictionary using the input ID
    if student_id_input in student_info:
        student = student_info[student_id_input]
        print(f"Student ID: {student[0]}")
        print(f"Name: {student[1]}")
    else:
        print(f"Student ID {student_id_input} not found in the dictionary.")

if __name__ == "__main__":
    main()
