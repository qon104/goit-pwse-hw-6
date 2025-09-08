import sqlite3
import random
from faker import Faker
from datetime import datetime, timedelta

# Ініціалізуємо Faker для української мови
fake = Faker("uk_UA")

conn = sqlite3.connect("university.db")
cur = conn.cursor()

# === Створюємо групи ===
groups = ["ІТ-101", "ІТ-102", "ІТ-103"]
cur.executemany("INSERT INTO groups(name) VALUES (?)", [(g,) for g in groups])

# === Створюємо викладачів ===
teachers = [fake.name() for _ in range(5)]
cur.executemany("INSERT INTO teachers(fullname) VALUES (?)", [(t,) for t in teachers])

# === Створюємо предмети ===
subjects = ["Математика", "Фізика", "Програмування", "Бази даних", "Алгоритми", "Комп'ютерні мережі"]
cur.executemany("INSERT INTO subjects(name, teacher_id) VALUES (?, ?)", 
                [(subj, random.randint(1, len(teachers))) for subj in subjects])

# === Створюємо студентів ===
students = [fake.name() for _ in range(50)]
cur.executemany("INSERT INTO students(fullname, group_id) VALUES (?, ?)", 
                [(s, random.randint(1, len(groups))) for s in students])

# === Створюємо оцінки ===
grades = []
for student_id in range(1, 51):
    for subject_id in range(1, len(subjects)+1):
        for _ in range(random.randint(5, 20)):
            grade = random.randint(60, 100)  # Оцінки за 100-бальною шкалою
            date = datetime.now() - timedelta(days=random.randint(0, 365))
            grades.append((student_id, subject_id, grade, date))

cur.executemany("INSERT INTO grades(student_id, subject_id, grade, date_of) VALUES (?, ?, ?, ?)", grades)

conn.commit()
conn.close()
print("✅ Дані успішно додано до бази!")
