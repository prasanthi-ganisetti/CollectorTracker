import sqlite3
from db import *
from Collection_Tracker import *
# === MAIN MENU ===
def menu():
    connect() 

    while True:
        print("\n ==== Movie Collection Tracker Menu ==== ")
        print("1. Add Movie")
        print("2. View All Movies")
        print("3. Search Movies")
        print("4. Update Movie Rating")
        print("5. Delete Movie")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_movie()
        elif choice == '2':
            view_movies()
        elif choice == '3':
            search_movies()
        elif choice == '4':
            update_movie()
        elif choice == '5':
            delete_movie()
        elif choice == '6':
            print(" Exiting Movie Tracker. Goodbye!")
            break
        else:
            print(" Invalid choice. Try again.")


if __name__ == "__main__":
    menu()
