from add_books import add
from issue_book import issue
from return_book import return_book
from show_books import show

def library():
    print("📢 NOTICE:")
    print("After 7 days fine applies:")
    print("Week1: ₹10/day | Week2: ₹20/day | Week3: ₹60/day")
    print("-" * 40)
    while True:
        print("\n1️⃣. Add Book📕")
        print("2️⃣. Show Book📚")
        print("3️⃣. Issue Book")
        print("4️⃣. Return Book")
        print("5️⃣. Exit Book")
        choice = int(input("👉 Enter your Choice: "))
        
        if choice==1: add()
        elif choice==2: show()
        elif choice==3: issue()
        elif choice==4: return_book()
        elif choice==5:
            print("Thank You 🙏")
            break
        else:
            print("Invalid choice ❌")

library()

    