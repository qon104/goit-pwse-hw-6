import sqlite3
import os

# Підключення до бази даних
DB_NAME = "university.db"
QUERIES_DIR = "queries"

def execute_query(filename):
    """Виконує SQL-запит з файлу"""
    with open(os.path.join(QUERIES_DIR, filename), "r", encoding="utf-8") as f:
        sql = f.read()

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute(sql)
    result = cur.fetchall()
    conn.close()
    return result

def print_result(title, rows):
    """Вивід результатів запиту"""
    print(f"\n{'=' * 70}")
    print(f"🔹 {title}")
    print(f"{'=' * 70}")
    if rows:
        for row in rows:
            print(" | ".join(str(item) for item in row))
    else:
        print("⚠️ Немає даних за цим запитом.")
    print()

def main():
    # Перевірка наявності бази даних
    if not os.path.exists(DB_NAME):
        print("❌ Файл бази даних не знайдено! Спочатку запусти create_db.py і seed_db.py.")
        return

    # Список файлів-запитів
    query_files = sorted([f for f in os.listdir(QUERIES_DIR) if f.endswith(".sql")])

    if not query_files:
        print("⚠️ У папці 'queries' немає файлів із запитами.")
        return

    # Виконання кожного запиту
    for i, file in enumerate(query_files, start=1):
        title = f"Результат запиту {i} ({file})"
        try:
            rows = execute_query(file)
            print_result(title, rows)
        except Exception as e:
            print(f"❌ Помилка у файлі {file}: {e}")

if __name__ == "__main__":
    main()
