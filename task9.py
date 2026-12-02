import sqlite3
import csv


conn = sqlite3.connect("my.db")
cur = conn.cursor()

cur.execute(
    "INSERT INTO users VALUES (1,'Иван')"
    )
cur.execute(
    "INSERT INTO users VALUES (2,'Вадим')"
    )
cur.execute(
    "INSERT INTO users VALUES (3,'Сергей')"
    )

cur.execute("SELECT * FROM users")
rows = cur.fetchall()

with open("users.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerow(["id", "name"])
    writer.writerows(rows)

conn.close()

print("Данные успешно экспортированы!")
