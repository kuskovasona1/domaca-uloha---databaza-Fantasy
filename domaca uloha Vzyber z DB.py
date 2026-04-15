from socket import fromfd
from tkinter.constants import BROWSE

import psycopg2

from Book import Kniha

conn = psycopg2.connect(
    host="host",
    database="database",
    user="user",
    password="password")
print(conn)

cursor = conn.cursor()

cursor.execute("""
SELECT books.book_id, books.title, genres.name
FROM books
JOIN genres ON books.genre_id = genres.genre_id
WHERE genres.name = %s
""", ('Fantasy',))
rows=cursor.fetchall()

knihy = []
knihy = [Kniha(row[0], row[1], row[2]) for row in rows]
for k in knihy:
    print(k)

cursor.close()
conn.close()