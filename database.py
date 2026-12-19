import sqlite3

DB_NAME = "library.db"


def create_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            author TEXT,
            publication_year INTEGER,
            genre TEXT,
            number_of_pages INTEGER,
            number_of_copies INTEGER
        )
    """)
    connection.commit()


def add_books(connection):
    books = [
        ("1984", "Джордж Оруэлл", 1949, "Антиутопия", 328, 5),
        ("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", 480, 4),
        ("Преступление и наказание", "Фёдор Достоевский", 1866, "Роман", 672, 3),
        ("Война и мир", "Лев Толстой", 1869, "Роман", 1225, 2),
        ("Гарри Поттер и философский камень", "Дж. К. Роулинг", 1997, "Фэнтези", 432, 6),
        ("Маленький принц", "Антуан де Сент-Экзюпери", 1943, "Сказка", 96, 7),
        ("451 градус по Фаренгейту", "Рэй Брэдбери", 1953, "Фантастика", 256, 4),
        ("Убийство в Восточном экспрессе", "Агата Кристи", 1934, "Детектив", 288, 3),
        ("Тихий Дон", "Михаил Шолохов", 1940, "Роман", 1328, 2),
        ("Властелин колец", "Дж. Р. Р. Толкин", 1954, "Фэнтези", 1178, 3),
    ]
    for book in books:
        connection.execute(
            """INSERT INTO books
               (name, author, publication_year, genre, number_of_pages, number_of_copies)
               VALUES (?, ?, ?, ?, ?, ?)""",
            book,
        )
    connection.commit()


def show_books(connection):
    cursor = connection.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        print(row)


if __name__ == "__main__":
    connection = sqlite3.connect(DB_NAME)
    create_table(connection)
    add_books(connection)
    show_books(connection)
    connection.close()