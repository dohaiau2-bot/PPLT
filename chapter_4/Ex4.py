class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = "Available"

    def display_info(self):
        print(f"ID: {self.book_id} | Title: {self.title} | Author: {self.author} | Status: {self.status}")

class LibraryManager:
    def __init__(self):
        self.book_list = []

    def add_book(self, new_book):
        self.book_list.append(new_book)
        print("Book added successfully!")

    def display_all(self):
        if not self.book_list:
            print("The library is empty.")
        for book in self.book_list:
            book.display_info()

    def borrow_book(self, book_id):
        for book in self.book_list:
            if book.book_id == book_id:
                if book.status == "Available":
                    book.status = "Borrowed"
                    print(f"Success! You have borrowed '{book.title}'.")
                    return
                else:
                    print("Error: Book is already borrowed.")
                    return
        print("Error: Book ID not found.")

def main():
    manager = LibraryManager()
    while True:
        print("\n--- LIBRARY MENU ---")
        print("1. Add a new book")
        print("2. Display all books")
        print("3. Borrow a book")
        print("4. Exit")
        choice = input("Select an option: ")

        if choice == '1':
            bid = input("Enter Book ID: ")
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            manager.add_book(Book(bid, title, author))
        elif choice == '2':
            manager.display_all()
        elif choice == '3':
            bid = input("Enter ID of book to borrow: ")
            manager.borrow_book(bid)
        elif choice == '4':
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()