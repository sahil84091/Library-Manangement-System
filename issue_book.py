from utils import issue_books
from utils import books
from datetime import datetime

def issue():
    book_name = input("Enter the Book name: ").upper()
    if book_name in books:
        books.remove(book_name)
        issue_books[book_name] = datetime.now()
        print("Books assigned successfully✅")
    else:
        print("Book not available🥺")