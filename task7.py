import sqlite3


# Подключаемся к базе данных
connection = sqlite3.connect("task7.db")
cursor = connection.cursor()

# Включаем проверку внешних ключей
cursor.execute("PRAGMA foreign_keys = ON")

# Создаём таблицу пользователей
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    )
""")

# Создаём таблицу писем
cursor.execute("""
    CREATE TABLE IF NOT EXISTS messages (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        text TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
        ON DELETE CASCADE
    )
""")

# Удаляем старые демонстрационные записи
cursor.execute("DELETE FROM messages")
cursor.execute("DELETE FROM users")

# Добавляем пользователей
cursor.executemany(
    "INSERT INTO users (id, name) VALUES (?, ?)",
    [
        (1, "Иван"),
        (2, "Вадим")
    ]
)

# Добавляем письма и указываем их авторов
cursor.executemany(
    "INSERT INTO messages (user_id, text) VALUES (?, ?)",
    [
        (1, "Привет!"),
        (1, "Как дела?"),
        (2, "Добрый день!")
    ]
)

connection.commit()

# Получаем пользователей вместе с их письмами
cursor.execute("""
    SELECT users.name, messages.text
    FROM users
    JOIN messages ON users.id = messages.user_id
""")

rows = cursor.fetchall()

# Выводим результат
for row in rows:
    print(f"Пользователь: {row[0]}, Письмо: {row[1]}")

connection.close()
