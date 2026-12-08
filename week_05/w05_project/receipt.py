"""
purpose:  Read a CSV file into a dictionary keyed by one of its columns.
author:   Augustine Okpe Oche
date:     06/12/2026
"""

import csv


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
    # Print a store name (you choose the name) at the top of the receipt.
    attachment = "=" * 45

    print(f"\n{attachment} Welcome to Malaga Store! {attachment}\n")

    # Call the read_dictionary function, store the returned dictionary in the variable products_dict.
    products_dict = read_dictionary("products.csv", 0)

    # Display the dictionary
    print("AVALAIBLE PRODUCTS:")
    for key, value in products_dict.items():
        print(f"Product ID: {key}, Product Info: {value}")

    # Open the request.csv file for reading.
    request_dict = read_dictionary("request.csv", 0)

    # Uses a loop to read and processes each row from the request.csv file. Within the body of the loop, your program must do the following for each row:
    # Use the requested product number to find the corresponding item in the products_dict.
    # Print the product name, requested quantity, and product price.
    print("\nREQUESTED PRODUCTS:")
    for product_id, request_info in request_dict.items():
        product_name = products_dict[product_id][1]
        requested_quantity = int(request_info[1])
        product_price = float(products_dict[product_id][2])
        print(
            f"Product Name: {product_name}, Requested Quantity: {requested_quantity}, Product Price: ${product_price:.2f}"
        )

    # Print the list of ordered items. Include the item name, quantity ordered and price per item.
    # Sum and print the number of ordered items.
    # Sum and print the subtotal due.
    # Compute and print the sales tax amount. Use 6% as the sales tax rate.
    # Compute and print the total amount due.
    # Print a thank you message.
    # Get the current date and time from your computer’s operating system and print the current date and time.
    # Include a try block and except blocks to handle FileNotFoundError, PermissionError, and KeyError.


if __name__ == "__main__":
    main()
