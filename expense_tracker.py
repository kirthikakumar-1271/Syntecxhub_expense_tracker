import csv
import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "transactions.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Type", "Category", "Amount"])


def add_transaction(transaction_type):
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, transaction_type, category, amount])

    print("Transaction added successfully!\n")


def view_transactions():
    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print("\t".join(row))
    except FileNotFoundError:
        print("No transactions found.")


def monthly_summary():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No data available.")
        return

    month = input("Enter Month (YYYY-MM): ")

    df["Date"] = pd.to_datetime(df["Date"])
    monthly_data = df[df["Date"].dt.strftime("%Y-%m") == month]

    income = monthly_data[monthly_data["Type"] == "Income"]["Amount"].sum()
    expense = monthly_data[monthly_data["Type"] == "Expense"]["Amount"].sum()

    print("\n===== Monthly Summary =====")
    print(f"Total Income : ₹{income}")
    print(f"Total Expense: ₹{expense}")
    print(f"Balance      : ₹{income - expense}\n")


def export_to_excel():
    try:
        df = pd.read_csv(FILE_NAME)
        df.to_excel("monthly_report.xlsx", index=False)
        print("Data exported to monthly_report.xlsx")
    except Exception as e:
        print("Error:", e)


def generate_chart():
    try:
        df = pd.read_csv(FILE_NAME)

        expenses = df[df["Type"] == "Expense"]

        if expenses.empty:
            print("No expense data available.")
            return

        category_total = expenses.groupby("Category")["Amount"].sum()

        print("\nChoose Chart Type")
        print("1. Bar Chart")
        print("2. Pie Chart")

        choice = input("Enter your choice: ")

        plt.figure(figsize=(8, 6))

        if choice == "1":
            category_total.plot(kind="bar")
            plt.title("Expenses by Category")
            plt.xlabel("Category")
            plt.ylabel("Amount")
            plt.tight_layout()
            plt.savefig("expense_bar_chart.png")

            print("Bar chart saved as expense_bar_chart.png")

        elif choice == "2":
            category_total.plot(
                kind="pie",
                autopct="%1.1f%%"
            )
            plt.title("Expense Distribution by Category")
            plt.ylabel("")
            plt.tight_layout()
            plt.savefig("expense_pie_chart.png")

            print("Pie chart saved as expense_pie_chart.png")

        else:
            print("Invalid choice!")
            return

        plt.show()

    except Exception as e:
        print("Error:", e)

def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Transactions")
        print("4. Monthly Summary")
        print("5. Export to Excel")
        print("6. Generate Chart")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_transaction("Income")

        elif choice == "2":
            add_transaction("Expense")

        elif choice == "3":
            view_transactions()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            export_to_excel()

        elif choice == "6":
            generate_chart()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()