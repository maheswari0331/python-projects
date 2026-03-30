from datetime import datetime, timedelta

class Book:
    def __init__(self, book_id, title, author, price, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.price = price
        self.copies = copies

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

class Library:
    def __init__(self):
        self.books = {}
        self.members = {}
        self.borrow_records = []

    # 1 & 2: Add books and members
    def add_book(self, book_id, title, author, price, copies):
        if book_id in self.books:
            print("Book already exists.")
        else:
            self.books[book_id] = Book(book_id, title, author, price, copies)
            print(f"Book '{title}' added successfully.")

    def add_member(self, member_id, name):
        if member_id in self.members:
            print("Member already exists.")
        else:
            self.members[member_id] = Member(member_id, name)
            print(f"Member '{name}' added successfully.")

    # 3: Borrow book
    def borrow_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Invalid member ID.")
            return

        if book_id not in self.books:
            print("Invalid book ID.")
            return

        book = self.books[book_id]

        if book.copies > 0:
            book.copies -= 1
            borrow_date = datetime.now()
            self.borrow_records.append({
                "member_id": member_id,
                "book_id": book_id,
                "borrow_date": borrow_date
            })
            print(f"Book '{book.title}' borrowed successfully.")
        else:
            print("Book not available.")

    # 4: Return book
    def return_book(self, member_id, book_id):
        for record in self.borrow_records:
            if record["member_id"] == member_id and record["book_id"] == book_id:
                self.borrow_records.remove(record)
                self.books[book_id].copies += 1
                print("Book returned successfully.")
                return
        print("This book was not borrowed by the member.")

    # 5: Display available books
    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books.values():
            if book.copies > 0:
                print(f"{book.title} - ₹{book.price} (Copies: {book.copies})")

    # 6: Books above a certain price
    def expensive_books(self, amount):
        print(f"\nBooks priced above ₹{amount}:")
        for book in self.books.values():
            if book.price > amount:
                print(f"{book.title} - ₹{book.price}")

    # 7: Borrowing details
    def borrowing_details(self):
        print("\nBorrowing Records:")
        for record in self.borrow_records:
            member = self.members[record["member_id"]]
            book = self.books[record["book_id"]]
            print(f"{member.name} borrowed '{book.title}' on {record['borrow_date']}")

    # 8: Total borrowed books
    def total_borrowed_books(self):
        print(f"\nTotal books borrowed: {len(self.borrow_records)}")

    # 9: Overdue books (limit = 7 days)
    def overdue_books(self):
        print("\nOverdue Books:")
        today = datetime.now()
        for record in self.borrow_records:
            if today - record["borrow_date"] > timedelta(days=7):
                member = self.members[record["member_id"]]
                book = self.books[record["book_id"]]
                print(f"{book.title} borrowed by {member.name} is overdue.")
library = Library()

# Add books
library.add_book(1, "Python Basics", "John Doe", 500, 3)
library.add_book(2, "Data Science", "Jane Smith", 800, 2)

# Add members
library.add_member(101, "Alice")
library.add_member(102, "Bob")

# Borrow books
library.borrow_book(101, 1)
library.borrow_book(102, 2)

# Display books
library.display_books()

# Expensive books
library.expensive_books(600)

# Borrowing details
library.borrowing_details()

# Total borrowed
library.total_borrowed_books()

# Return book
library.return_book(101, 1)

# Overdue check
library.overdue_books()