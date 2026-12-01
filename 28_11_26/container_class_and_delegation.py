class Book:
    def __init__(self, title):
        self.title = title
    
    def display(self):
        print(f"Book:{self.title}")


class Library: # container class
    def __init__(self):
        self.book = [] # stores book object

    def add_books(self, book):
        self.books.append(book)

    def show_catalog(self):
        for b in self.books:
            b.display() #Delegation : Library asks book to display itself
            