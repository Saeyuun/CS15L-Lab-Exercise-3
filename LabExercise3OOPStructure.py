class Book:
    def __init__(self, title, author, year, available):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def add_book(self):
        self.title = title
        self.author = author
        self.year = year
        print(
            f"Book '{self.title}' by {self.author} ({self.year}) added to the library."
        )

    def borrow_book(self):
        self.available = False
        print(
            f"Book '{self.title}' by {self.author} ({self.year}) borrowed from the library."
        )

    def display_book(self):
        print(
            f"Book '{self.title}' by {self.author} ({self.year}) displayed in the library. \n Available: {self.available}"
        )

    def return_book(self):
        self.available = True
        print(
            f"Book '{self.title}' by {self.author} ({self.year}) returned to the library."
        )


## Initialization for variables
available = None
title = None
author = None
year = None
book = Book(title, author, year, available)
loop = True

## Sinugdanan sa tanan
while loop:
    print("=====================================")
    print("""Welcome to the Ruina's Library!
    What would you like to do?
    1. Add a book
    2. Borrow a book
    3. Display a book
    4. Return a book
    5. Exit
    """)
    choice = input()

    ## Adding book
    if choice == "1":
        available = True
        title = input("Enter the title of the book: ")
        author = input("Enter the author of the book: ")
        year = input("Enter the year of publication: ")
        book.add_book()

    ## Borrow Book
    elif choice == "2":
        if book.available == True:
            book.borrow_book()
        else:
            print("Sorry, the book is not available.")

    ## Display Book
    elif choice == "3":
        book.display_book()

    ## Return Book
    elif choice == "4":
        if book.available == False:
            book.return_book()
        else:
            print("You still have the book.")

    elif choice == "5":
        print("Exiting the library...")
        loop = False
    else:
        print("Invalid choice!")
