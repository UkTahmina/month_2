import sqlite3

def create_table(connection):
    connection.execute('''
    CREATE TABLE IF NOT EXISTS books (
        name TEXT,
        author TEXT,
        publication_year INTEGER,
        genre TEXT,
        number_of_pages INTEGER,
        number_of_copies INTEGER
    )
    ''')

def add_book(connection, name, author, publication_year, genre, number_of_pages, number_of_copies):
    connection.execute('''
        INSERT INTO books 
        (name, author, publication_year, genre, number_of_pages, number_of_copies) VALUES
        (?, ?, ?, ?, ?, ?)''', (name, author, publication_year, genre, number_of_pages, number_of_copies)
    )
    connection.commit()

def get_all_books(connection):
    to_return = connection.execute('''
        SELECT * FROM books
    ''').fetchall()
    return to_return

if __name__ == "__main__":
    conn = sqlite3.connect('books.db')

    create_table(conn)

    add_book(conn, name='Убийство в "Восточном Экспрессе"', author="Агата Кристи",
             publication_year=1934, genre="детектив", number_of_pages=317, number_of_copies=1000)
    add_book(conn, name="Скрюченный Домишко", author="Агата Кристи",
             publication_year=1949, genre="детектив", number_of_pages=315, number_of_copies=1000)
    add_book(conn, name="Идиот", author="Федор Достаевский", publication_year=1874,
             genre="философский роман", number_of_pages=639, number_of_copies=99)
    add_book(conn, name="Безмолвный пациент", author="Алекса Михаэлидеса",
             publication_year=2019, genre="психологический триллер и детектив",
             number_of_pages=352, number_of_copies=100)
    add_book(conn, name="Алхимик", author="Пауло Коэльо", publication_year=1988,
             genre="роман-притча, философская проза", number_of_pages=224, number_of_copies=100)
    add_book(conn, name="Плаха", author="Чингиз Айтматов", publication_year=1986,
             genre="роман", number_of_pages=350, number_of_copies=100)
    add_book(conn, name="Бегущий в лабиринте", author="Джеймс Дэшнер", publication_year=2009,
             genre="антиутопия", number_of_pages=444, number_of_copies=10)
    add_book(conn, name="Властелин колец: Братство Кольца", author="Дж. Р. Р. Толкин", publication_year=1954,
             genre="фэнтези", number_of_pages=480, number_of_copies=10)
    add_book(conn, name="Ведьмак: Последнее желание", author="Анджей Сапоковский", publication_year=1993,
             genre="фэнтези", number_of_pages=318, number_of_copies=15)
    add_book(conn, name="Голодные игры", author="Сьюзен Коллинз", publication_year=2008,
             genre="антиутопия", number_of_pages=382, number_of_copies=5)

    result = get_all_books(conn)
    print(result)

    conn.close()

