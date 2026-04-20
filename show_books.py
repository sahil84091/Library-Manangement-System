from utils import books

def show():
    if len(books) == 0: print("Books Not Available")
    else:
        for i in books:
            print(i)