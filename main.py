"""
Employee Database Management System
Author: Anand Kumar
Description: A command-line CRUD application to manage employee records using Python and SQLite.
"""

from utils.db import initialize_db
from utils.operations import (
    add_employee,
    view_all_employees,
    search_employee,
    update_employee,
    delete_employee
)


def main_menu():
    print("\n" + "=" * 45)
    print("   EMPLOYEE DATABASE MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1. Add New Employee")
    print("  2. View All Employees")
    print("  3. Search Employee by ID or Name")
    print("  4. Update Employee Details")
    print("  5. Delete Employee")
    print("  6. Exit")
    print("=" * 45)
    return input("  Enter your choice (1-6): ").strip()


def main():
    # Initialize the database and create tables if not exists
    initialize_db()
    print("\nDatabase initialized successfully.")

    while True:
        choice = main_menu()

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_all_employees()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            update_employee()
        elif choice == "5":
            delete_employee()
        elif choice == "6":
            print("\nExiting... Goodbye!\n")
            break
        else:
            print("\n[!] Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
