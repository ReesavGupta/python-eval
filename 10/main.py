from typing import List
class NocopiesError(Exception):
    def __init__(self,  message = "No copies left") -> None:
        super().__init__(message)

class Book:
    def __init__(self, title, author, isbn, copies) -> None:
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    def __str__(self) -> str:
        return f"{self.title} by {self.author} (ISBN: {self.isbn} - Copies: {self.copies})"

    def borrow(self):
        if self.copies >0:
            self.copies -= 1
        else:
            raise NocopiesError(f"No copies left for {self.title}")
    
    def return_boook(self):
        self.copies += 1
    

class Ebook(Book):
    def __init__(self, title, author, isbn, file_size) -> None:
        super().__init__(title, author, isbn, copies=float("inf"))
        self.file_size = file_size
    
    def __str__(self) -> str:
        return f"{self.title} by {self.author} (EBOOK: {self.file_size})"

    def borrow(self):
        print("borrowed ebook")

class Library:
    def __init__(self) -> None:
        self._books = []

    def add_book(self, book: Book):
        self._books.append(book)
    
    def find_book_by_author(self, author) -> List[Book]:
        return [book for book in self._books if book.author.lower() == author.lower()]

    def __len__(self):
        return len(self._books)

    def __getitem__(self, index):
        return self._books[index]


if __name__ == "__main__":
    b1 = Book("Harry Potter1", "Jk rowling1", 111, 3)
    b2 = Book("Harry Potter2", "Jk rowling2", 112, 2)
    b3 = Ebook("Harry Potter3", "Jk rowling3", 113, 100)

    lib = Library()
    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)

    try:      
        b1.borrow()
        b2.borrow()
        b2.borrow()
        b2.borrow()
    except NocopiesError as e:
        print(e)
    
    b3.borrow()

    found = lib.find_book_by_author("Jk rowling3")

    for book in found:
        print(book)


