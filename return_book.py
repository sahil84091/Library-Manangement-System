from utils import issue_books , books
from datetime import datetime

def calculate_fine(days):
    fine = 0
    rate = 10
    week = 1

    while days > 0:
        current_days = min(days, 7)
        fine += current_days * rate
        days -= current_days
        week += 1
        rate *= week

    return fine

def return_book():
    book_name = input("Enter book name to return: ").upper()

    if book_name in issue_books:
        issue_date = issue_books[book_name]
        return_date = datetime.now()

        days = (return_date - issue_date).days

        allowed_days = 7

        if days <= allowed_days:
            print("✅ Book returned on time")
        else:
            late_days = days - allowed_days
            fine = calculate_fine(late_days)
            print(f"💸 Late by {late_days} days")
            print(f"Fine: ₹{fine}")

        books.append(book_name)
        del issue_books[book_name]

    else:
        print("❌ Book not issued")