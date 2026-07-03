import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Reset@1998",
    database="student"
)

mycursor = conn.cursor()

mycursor.execute("SELECT * FROM students")

rows = mycursor.fetchall()

for row in rows:
    print(row)

conn.close()