import sqlite3


conn = sqlite3.connect("my.db")
cur = conn.cursor()

cur.execute(
    "CREATE TABLE IF NOT EXISTS users (id INTEGER, name TEXT)"
    )
cur.execute(
    "CREATE TABLE IF NOT EXISTS letters (id INTEGER, name TEXT)"
    )
conn.commit()
