# Library Management System

available_books = []
issued_books = []


# Add Book
def add_book():
    book = input("Enter Book Name: ")

    if book in available_books or book in issued_books:
        print("Book already exists in the library!")
    else:
        available_books.append(book)
        print("Book Added Successfully!")


# Issue Book
def issue_book():
    if len(available_books) == 0:
        print("No books available to issue!")
        return

    book = input("Enter Book Name to Issue: ")

    if book in available_books:
        available_books.remove(book)
        issued_books.append(book)
        print("Book Issued Successfully!")
    else:
        print("Book Not Available!")


# Return Book
def return_book():
    if len(issued_books) == 0:
        print("No books have been issued!")
        return

    book = input("Enter Book Name to Return: ")

    if book in issued_books:
        issued_books.remove(book)
        available_books.append(book)
        print("Book Returned Successfully!")
    else:
        print("This book was not issued from this library!")


# Display Available Books
def display_available_books():
    if len(available_books) == 0:
        print("\nNo Available Books.")
    else:
        print("\n===== AVAILABLE BOOKS =====")
        for book in available_books:
            print("-", book)


# Display Issued Books
def display_issued_books():
    if len(issued_books) == 0:
        print("\nNo Issued Books.")
    else:
        print("\n===== ISSUED BOOKS =====")
        for book in issued_books:
            print("-", book)


# Main Menu
while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Display Available Books")
    print("5. Display Issued Books")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        issue_book()

    elif choice == "3":
        return_book()

    elif choice == "4":
        display_available_books()

    elif choice == "5":
        display_issued_books()

    elif choice == "6":
        print("Thank You for using Library Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")