import sqlite3

def create_db():
    conn = sqlite3.connect("university.db")
    cur = conn.cursor()

    # Удаляем старые таблицы, если они есть
    cur.execute("DROP TABLE IF EXISTS grades")
    cur.execute("DROP TABLE IF EXISTS subjects")
    cur.execute("DROP TABLE IF EXISTS teachers")
    cur.execute("DROP TABLE IF EXISTS students")
    cur.execute("DROP TABLE IF EXISTS groups")

    # Таблица групп
    cur.execute("""
    CREATE TABLE groups (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
    """)

    # Таблица студентов
    cur.execute("""
    CREATE TABLE students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        group_id INTEGER,
        FOREIGN KEY (group_id) REFERENCES groups (id)
    )
    """)

    # Таблица преподавателей
    cur.execute("""
    CREATE TABLE teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL
    )
    """)

    # Таблица предметов
    cur.execute("""
    CREATE TABLE subjects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        teacher_id INTEGER,
        FOREIGN KEY (teacher_id) REFERENCES teachers (id)
    )
    """)

    # Таблица оценок студентов
    cur.execute("""
    CREATE TABLE grades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject_id INTEGER,
        grade INTEGER,
        date_of TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students (id),
        FOREIGN KEY (subject_id) REFERENCES subjects (id)
    )
    """)

    conn.commit()
    conn.close()
    print("База данных успешно создана!")

if __name__ == "__main__":
    create_db()
