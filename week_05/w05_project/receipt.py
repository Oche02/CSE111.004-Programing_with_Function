"""
Purpose:  Read a CSV file into a dictionary keyed by one of its columns.
Author:   Augustine Okpe Oche
Date:     06/12/2026
Enhancement: I wrote read_rows() function to read all non-empty data rows from a CSV file, preserving duplicates.
"""

import csv
import datetime


def read_rows(filename):
    """Read all non-empty data rows from a CSV file, preserving duplicates."""
    with open(filename, "rt", newline="", encoding="utf-8-sig") as csv_file:
        reader = csv.reader(csv_file)
        next(reader, None)
        return [items for items in reader if items]


def read_dictionary(filename, key_column_index):
    """Read a CSV file into a dictionary keyed by one of its columns.

    Parameters
        filename: path to the CSV file to read
        key_column_index: which column to use for dictionary keys
    Returns: a dictionary whose values are complete CSV rows
    """
    # Store each CSV row under the value from the selected column.
    dictionary = {}

    for items in read_rows(filename):
        key = items[key_column_index]
        dictionary[key] = items

    return dictionary


def main():
    try:
        # Print a store name at the top of the receipt.
        attachment = "=" * 45
        print(f"\n{attachment} Welcome to Malaga Store! {attachment}\n")

        # Call the read_dictionary function, store the returned dictionary in the variable products_dict.
        products_dict = read_dictionary("products.csv", 0)

        # Keep request rows in a list so repeated product IDs are not overwritten.
        request_rows = read_rows("request.csv")

        print("REQUESTED PRODUCTS:\n")
        for request_info in request_rows:
            product_id = request_info[0]
            product_name = products_dict[product_id][1]
            requested_quantity = int(request_info[1])
            product_price = float(products_dict[product_id][2])
            print(f"Product Name: {product_name}, Requested Quantity: {requested_quantity}, Product Price: ${product_price:.2f}")

        # Calculate and print the total number of ordered items, subtotal due, sales tax amount, and total amount due.
        total_items = sum(int(request_info[1]) for request_info in request_rows)
        print(f"\nTotal number of ordered items: {total_items}\n")

        total_due = sum(
            int(request_info[1]) * float(products_dict[request_info[0]][2])
            for request_info in request_rows
        )
        print(f"Subtotal due: ${total_due:.2f}\n")

        sales_tax = total_due * 0.06
        print(f"Sales tax amount: ${sales_tax:.2f}\n")

        total_amount_due = total_due + sales_tax
        print(f"Total amount due: ${total_amount_due:.2f}\n")

        print("Thank you for shopping at Malaga Store!")
        current_date_time = datetime.datetime.now()
        print(f"Current date and time: {current_date_time}\n")

    # Handle exceptions for file not found, permission errors, and missing product IDs.
    except FileNotFoundError as error:
        print(f"Error: Required file not found: {error.filename}")

    except PermissionError as error:
        print(f"Error: Permission denied while opening a file: {error.filename}")

    except KeyError as error:
        print(f"Error: Product ID {error.args[0]} was not found in products.csv.")

if __name__ == "__main__":
    main()
