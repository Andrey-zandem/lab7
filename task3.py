import sqlite3


connection = sqlite3.connect("my.db")
cursor = connection.cursor()

cursor.execute("INSERT INTO users VALUES (1, 'Иван')")
cursor.execute("INSERT INTO users VALUES (2, 'Вадим')")
cursor.execute("INSERT INTO users VALUES (3, 'Сергей')")

connection.commit()

cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()

print(rows)

connection.close()
