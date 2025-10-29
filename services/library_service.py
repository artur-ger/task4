from typing import List, Optional
from models.book import Book
from models.library import Library
from exceptions.custom_exceptions import BookNotAvailable
from utils.decorators import log_operation

@log_operation
def add_book(library: Library, book: Book) -> Library:
    library.books.append(book)
    return library

@log_operation
def find_book(library: Library, title: str) -> Optional[Book]:
    for book in library.books:
        if book.title == title:
            return book
    return None

@log_operation
def is_book_borrow(library: Library, title: str) -> Book:
    book = find_book(library, title)
    if not book:
        raise ValueError(f"Книга '{title}' не найдена")
    if not book.available:
        raise BookNotAvailable(f"Книга '{title}' недоступна для выдачи")
    book.available = False
    return book

@log_operation
def return_book(library: Library, title: str) -> Book:
    book = find_book(library, title)
    if not book:
        raise ValueError(f"Книга '{title}' не найдена")
    book.available = True
    return book