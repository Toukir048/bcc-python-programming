valid_genres = ("Fiction", "Science", "History", "Technology")
borrowed_book_ids = set()

books = [
    {"id": 1, "title": "Python Basics", "author": "John Smith", "genre": "Technology", "available": True},
    {"id": 2, "title": "World History", "author": "David Brown", "genre": "History", "available": True},
    {"id": 3, "title": "Space Science", "author": "Sarah Khan", "genre": "Science", "available": True},
]


def add_book():
    book_id = int(input("Enter book ID: "))
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    genre = input("Enter genre: ").title()

    if genre not in valid_genres:
        print("Invalid genre!")
        print(f"Valid genres are: {valid_genres}")
        return

    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    books.append({
        "id": book_id,
        "title": title,
        "author": author,
        "genre": genre,
        "available": True
    })

    print("Book added successfully!")


def borrow_book():
    book_id = int(input("Enter book ID to borrow: "))

    for book in books:
        if book["id"] == book_id:
            if book["available"]:
                book["available"] = False
                borrowed_book_ids.add(book_id)
                print(f"You borrowed: {book['title']}")
            else:
                print("Book is already borrowed!")
            return

    print("Book not found!")


def return_book():
    book_id = int(input("Enter book ID to return: "))

    for book in books:
        if book["id"] == book_id:
            if book_id in borrowed_book_ids:
                book["available"] = True
                borrowed_book_ids.remove(book_id)
                print(f"You returned: {book['title']}")
            else:
                print("This book was not borrowed.")
            return

    print("Book not found!")


def search_by_genre():
    genre = input("Enter genre to search: ").title()

    matched_books = [book for book in books if book["genre"] == genre]

    if matched_books:
        print(f"\nBooks in {genre} genre:")
        for book in matched_books:
            status = "Available" if book["available"] else "Borrowed"
            print(f"{book['id']} - {book['title']} by {book['author']} ({status})")
    else:
        print("No books found in this genre.")


def show_stats():
    total_books = len(books)
    available_count = len([book for book in books if book["available"]])

    genre_distribution = {
        genre: len([book for book in books if book["genre"] == genre])
        for genre in valid_genres
    }

    print("\n" + "=" * 50)
    print(f"{'LIBRARY STATISTICS':^50}")
    print("=" * 50)
    print(f"Total Books: {total_books}")
    print(f"Available Books: {available_count}")
    print(f"Borrowed Book IDs: {borrowed_book_ids}")
    print(f"Genre Distribution: {genre_distribution}")
    print("=" * 50)


while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search by Genre")
    print("5. Show Stats")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        borrow_book()
    elif choice == "3":
        return_book()
    elif choice == "4":
        search_by_genre()
    elif choice == "5":
        show_stats()
    elif choice == "6":
        print("Program exited.")
        break
    else:
        print("Invalid choice! Please try again.")