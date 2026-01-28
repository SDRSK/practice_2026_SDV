class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

class Book:
    def __init__(self, title):
        self.title = title
        self.__borrowed = False  

    def borrow(self):
        if not self.__borrowed:
            self.__borrowed = True
            print(f"{self.title} взято")
        else:
            print(f"{self.title} вже взято")

    @property
    def borrowed(self):
        return self.__borrowed

class Reader:
    def __init__(self, name):
        self.name = name

    def borrow_book(self, book):
        book.borrow()

lib = Library("Моя бібліотека")
b1 = Book("Python 101")
b2 = Book("Алгоритми")
r = Reader("Dima")

lib.add_book(b1)
lib.add_book(b2)
r.borrow_book(b1)
r.borrow_book(b1)
