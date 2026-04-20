from utils import books

def add():
    book_name = input("Enter the name of Book to add: ").upper()
    books.append(book_name)
    print(f"{book_name} is added✅")