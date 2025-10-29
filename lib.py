from pydantic import BaseModel, EmailStr
from typing import List, Optional


class Book(BaseModel):
    title: str
    author: str
    year: int
    available: bool
    categories: List[str] = []


class User(BaseModel):
    name: str
    email: EmailStr
    membership_id: str


def find_book(books: List[Book], title: str) -> Optional[Book]:
    for book in books:
        if book.title == title:
            return book
    return None


class BookNotAvailable(Exception):
    pass


def log_operation(func):
    def wrapper(*args, **kwargs):
        print(f"Выполняется операция: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Операция {func.__name__} завершена.")
        return result

    return wrapper


@log_operation
def add_book(books: List[Book], book: Book) -> List[Book]:
    books.append(book)
    return books


@log_operation
def is_book_borrow(books: List[Book], title: str) -> bool:
    book = find_book(books, title)
    if book and book.available:
        return True
    raise BookNotAvailable(f"Книга '{title}' недоступна для выдачи.")


@log_operation
def return_book(books: List[Book], title: str) -> bool:
    book = find_book(books, title)
    if book:
        book.available = True
        return True
    return False


class Library(BaseModel):
    books: List[Book] = []
    users: List[User] = []

    def total_books(self) -> int:
        return len(self.books)
