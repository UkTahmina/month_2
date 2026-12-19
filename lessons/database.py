import sqlite3


def create_tables(connection):
    # для начала нужно создать таблицу
    connection.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        city TEXT
    )
    """)

# CRUD - Create=INSERT, Read=SELECT, Update, Delete
def add_student(connection, name, age, city):
    print(f"внутри add student {name, age, city}")
    # добавим данные
    connection.execute("""
       INSERT INTO students (name, age, city) VALUES
       (?, ?, ?)
       """, (name, age, city)
    )

    # connection.commit()


def get_all_students(connection):
    # to_return = connection.execute(
    #     "SELECT * FROM students"
    # ).fetchall()
    to_return = connection.execute("""
        SELECT name, id FROM students
    """).fetchall()
    return to_return

def get_student(connection, student_id):
    to_return = connection.execute("""
        SELECT * FROM students WHERE id = ?
        """, (student_id,)
    ).fetchone()
    return to_return

def get_student_by_name(connection, name):
    to_return = connection.execute("""
        SELECT * FROM students WHERE name = ?
        """, (name,)
    ).fetchall()
    return to_return

def delete_student(connection, student_id):
    connection.execute("""
        DELETE FROM students WHERE id = ?
        """, (student_id,)
    )
    connection.commit()

def update_student(
        connection,
        student_id,
        name,
        age,
        city
):
    connection.execute("""
    UPDATE students 
    SET name = ?, age = ?, city = ?
    WHERE id = ?
    """, (name, age, city, student_id)
    )
    connection.commit()

if __name__ == '__main__':
    conn = sqlite3.connect('database.db')

    create_tables(conn)

    add_student(conn, name="Poppy", age=35, city="Bishkek")
    add_student(conn, name="Maga", age=24, city="Karakol")
    add_student(conn, name="Zalkar", age=25, city="Karakol")
    add_student(conn, name="Damir", age=45, city="Kara-Balta")
    add_student(conn, name="Ali", age=20, city="Bishkek")


    result = get_all_students(conn)
    print(result)
    for row in result:
        print(row)

    my_student = get_student(conn, 2)
    print(my_student)

    my_students = get_student_by_name(conn, name="Poppy")
    print(my_students)

    print("=== удаление ===")
    delete_student(conn, 1)
    result = get_all_students(conn)
    print(result)

    update_student(conn, student_id=2, name="Iskender", age=24, city="Karakol")
    my_student = get_student(conn, 2)
    print(my_student)

    conn.close()

