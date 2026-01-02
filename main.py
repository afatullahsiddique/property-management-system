# main.py 

from auth import login, add_admin
from data_store import properties, add_property, view_all_properties
from search import search_properties
from report import generate_report
from utils import admin_menu, user_menu


def admin_panel():
    while True:
        admin_menu()
        choice = input("Select option: ")

        if choice == "1":
            view_all_properties()

        elif choice == "2":
            results = search_properties(properties)
            for r in results:
                print(r)
            generate_report(results)

        elif choice == "3":
            add_property()

        elif choice == "4":
            add_admin()

        elif choice == "5":
            break

        else:
            print("Invalid choice\n")


def user_panel():
    while True:
        user_menu()
        choice = input("Select option: ")

        if choice == "1":
            view_all_properties()

        elif choice == "2":
            results = search_properties(properties)
            for r in results:
                print(r)
            generate_report(results)

        elif choice == "3":
            break

        else:
            print("Invalid choice\n")


def main():
    print("PROPERTY MANAGEMENT SYSTEM\n")

    role = None
    while not role:
        role = login()

    if role == "admin":
        admin_panel()
    else:
        user_panel()


if __name__ == "__main__":
    main()
