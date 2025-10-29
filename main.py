from models.book import Book
from models.user import User
from models.library import Library
from services.library_service import add_book, find_book, is_book_borrow, return_book

if __name__ == "__main__":
    # Создаём библиотеку
    lib = Library(books=[], users=[])

    # Добавляем пользователя
    user = User(name="Алиса", email="alice@example.com", membership_id="U001")
    lib.users.append(user)

    # Создаём и добавляем книгу
    book1 = Book(
        title="1984",
        author="Джордж Оруэлл",
        year=1949,
        categories=["антиутопия", "роман"]
    )
    add_book(lib, book1)

    print("Всего книг:", lib.total_books())

    # Выдача книги
    borrowed = is_book_borrow(lib, "1984")
    print(f"Книга выдана: {borrowed.title}, доступна: {borrowed.available}")

    # Возврат книги
    returned = return_book(lib, "1984")
    print(f"Книга возвращена: {returned.title}, доступна: {returned.available}")