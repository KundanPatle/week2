from library import Library
from book import PhysicalBook, EBook
from user import User

lib = Library()

while True:
    print("\n--- Library Management System ---")
    print("1. Add Physical Book")
    print("2. Add EBook")
    print("3. Add User")
    print("4. Search Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        lib.add_book(PhysicalBook(
            input("ID: "), input("Title: "), input("Author: "), input("Shelf No: ")
        ))

    elif choice == "2":
        lib.add_book(EBook(
            input("ID: "), input("Title: "), input("Author: "), input("File Size (MB): ")
        ))

    elif choice == "3":
        lib.add_user(User(input("User ID: "), input("Name: ")))

    elif choice == "4":
        lib.search_book(input("Keyword: "))

    elif choice == "5":
        lib.borrow_book(input("User ID: "), input("Book ID: "))

    elif choice == "6":
        lib.return_book(input("User ID: "), input("Book ID: "))

    elif choice == "7":
        break

    else:
        print("Invalid choice")
