import sqlite3

connection = sqlite3.connect("my.db")
cursor = connection.cursor()

# Создаём таблицу для хранения операций
cursor.execute("""
    CREATE TABLE IF NOT EXISTS operations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT NOT NULL
    )
""")

connection.commit()

try:
    # Начинаем транзакцию
    cursor.execute("BEGIN")

    # Добавляем первую запись
    cursor.execute(
        "INSERT INTO operations (description) VALUES (?)",
        ("Добавление пользователя",)
    )

    # Добавляем вторую запись
    cursor.execute(
        "INSERT INTO operations (description) VALUES (?)",
        ("Обновление данных",)
    )

    # Сохраняем обе операции
    connection.commit()

    print("Транзакция успешно выполнена!")

except sqlite3.Error as error:
    # При ошибке отменяем все изменения
    connection.rollback()

    print("Ошибка:", error)

finally:
    # Закрываем соединение с базой данных
    connection.close()