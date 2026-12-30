
from datetime import date

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        isbn = isbn.replace("-", "")
        return isbn.isdigit() and len(isbn) in (10, 13)


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}
        self.fine_balance = 0


class Library:
    default_loan_days = 14

    def __init__(self):
        self.books = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Invalid loan days")
        cls.default_loan_days = days

    def add_book(self, book):
        if not Book.valid_isbn(book.isbn):
            raise ValueError("Invalid ISBN")

        self.books[book.isbn] = book

    def search(self, query):
        return [
            b for b in self.books.values()
            if query.lower() in b.title.lower()
            or query.lower() in b.author.lower()
        ]

    def issue(self, isbn, member_id):
        book = self.books[isbn]
        member = self.members[member_id]

        if not book.available:
            raise ValueError("Book unavailable")

        if len(member.borrowed) >= 3:
            raise ValueError("Borrowing limit reached")

        book.available = False
        member.borrowed[isbn] = date.today()
        self.log.append(f"Issued {isbn} to {member_id}")

    def return_book(self, isbn, member_id, late_days):
        member = self.members[member_id]
        book = self.books[isbn]

        if isbn not in member.borrowed:
            raise ValueError("Book not borrowed by this member")

        fine = max(0, late_days) * 5
        member.fine_balance += fine

        del member.borrowed[isbn]
        book.available = True

        self.log.append(f"Returned {isbn}, fine {fine}")
        return fine


library = Library()

library.add_book(Book("1234567890", "Python Basics", "John Smith"))
library.add_book(Book("9781234567890", "Data Structures", "Rita Sharma"))

library.members["M01"] = Member("M01", "Student")

while True:
    print("\n1 Search Book")
    print("2 Issue Book")
    print("3 Return Book")
    print("4 Add Member")
    print("5 Transaction Log")
    print("0 Exit")

    ch = input("Enter choice: ")

    try:
        if ch == "0":
            break

        elif ch == "1":
            query = input("Enter title or author: ")
            for b in library.search(query):
                print(b.title, b.author, b.available)

        elif ch == "2":
            isbn = input("Enter ISBN: ")
            mid = input("Enter Member ID: ")
            library.issue(isbn, mid)
            print("Book issued")

        elif ch == "3":
            isbn = input("Enter ISBN: ")
            mid = input("Enter Member ID: ")
            days = int(input("Late days: "))
            print("Fine:", library.return_book(isbn, mid, days))

        elif ch == "4":
            mid = input("Member ID: ")
            name = input("Member name: ")
            library.members[mid] = Member(mid, name)

        elif ch == "5":
            print(*library.log, sep="\n")

        else:
            print("Invalid choice")

    except (KeyError, ValueError) as e:
        print("Error:", e)
