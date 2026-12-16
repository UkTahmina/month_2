import sqlite3


if __name__ == '__main__':
    conn = sqlite3.connect('database.db')
    # для начала нужно создать таблицу
    conn.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        city TEXT
    )
    """)



    conn.close()

