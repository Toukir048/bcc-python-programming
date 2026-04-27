class Book:
    def __init__(self, title, author, isbn, available=True, borrow_count=0):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available
        self.borrow_count = borrow_count

    def checkout(self):
        if self.available:
            self.available = False
            self.borrow_count += 1
            print(f"The book '{self.title}' has been checked out.")
        else:
            print(f"Sorry, the book '{self.title}' is currently unavailable.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"The book '{self.title}' has been returned.")
        else:
            print(f"The book '{self.title}' was not checked out.")

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"ISBN: {self.isbn}")
        print(f"Available: {self.available}")
        print(f"Borrow Count: {self.borrow_count}")
        print("=" * 30)


class Library:
    def __init__(self, name, books=[]):
        self.name = name
        self.books = books

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added to the library.")

    def find_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        print(f"Book '{title}' not found in the library.")
        return None

    def show_all_books(self):
        print(f"\nAll books in {self.name}:")
        for book in self.books:
            book.display_info()

    def get_available(self):
        available_books = [book for book in self.books if book.available]
        return available_books


# Creating some books
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565")
book2 = Book("1984", "George Orwell", "9780451524935")
book3 = Book("To Kill a Mockingbird", "Harper Lee", "9780061120084")
book4 = Book("The Catcher in the Rye", "J.D. Salinger", "9780316769488")
book5 = Book("Pride and Prejudice", "Jane Austen", "9781503290563")

# Creating a library and adding books
library = Library("City Library")
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

# Displaying all books
library.show_all_books()

# Checking out a book and returning it
book_to_checkout = library.find_book("1984")
if book_to_checkout:
    book_to_checkout.checkout()

# Displaying all books after checkout
library.show_all_books()

# Returning a book
if book_to_checkout:
    book_to_checkout.return_book()

# Displaying all books after return
library.show_all_books()

# Checking available books
available_books = library.get_available()
print("\nAvailable Books:")
for book in available_books:
    book.display_info()