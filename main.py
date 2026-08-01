import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])


# Menu
def menu():
    print("\n" + "=" * 40)
    print("      EXPENSE TRACKER SYSTEM")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Total Expense")
    print("5. Exit")
    print("=" * 40)


# Add Expense
def add_expense():

    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    amount = input("Enter Amount: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, description, amount])

    print("\n✅ Expense Added Successfully!")


# View Expenses
def view_expenses():

    print("\n" + "=" * 70)
    print("                     ALL EXPENSES")
    print("=" * 70)

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader, None)  # Skip Header

        for row in reader:

            print("-" * 70)
            print(f"Date        : {row[0]}")
            print(f"Category    : {row[1]}")
            print(f"Description : {row[2]}")
            print(f"Amount      : ₹{row[3]}")


# Delete Expense
def delete_expense():

    rows = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("\nNo Expenses Found!")
        return

    print("\n========= EXPENSE LIST =========")

    for i in range(1, len(rows)):
        print(f"{i}. {rows[i][0]} | {rows[i][1]} | {rows[i][2]} | ₹{rows[i][3]}")

    try:

        index = int(input("\nEnter Expense Number to Delete: "))

        if index < 1 or index >= len(rows):
            print("Invalid Choice!")
            return

        rows.pop(index)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(rows)

        print("\n✅ Expense Deleted Successfully!")

    except ValueError:
        print("Please enter a valid number.")


# Total Expense
def total_expense():

    total = 0

    with open(FILE_NAME, "r", newline="") as file:

        reader = csv.reader(file)

        next(reader, None)  # Skip Header

        for row in reader:

            try:
                total += float(row[3])
            except ValueError:
                pass

    print("\n" + "=" * 40)
    print(f"💰 Total Expense : ₹{total:.2f}")
    print("=" * 40)


# Main Program
while True:

    menu()

    choice = input("Enter your choice (1-5): ")

    if choice == "1":

        add_expense()

    elif choice == "2":

        view_expenses()

    elif choice == "3":

        delete_expense()

    elif choice == "4":

        total_expense()

    elif choice == "5":

        print("\nThank you for using Expense Tracker.")
        break

    else:

        print("\nInvalid Choice! Please try again.")