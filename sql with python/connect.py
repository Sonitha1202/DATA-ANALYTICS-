import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Reset@1998",
    database="joins_sql"
)

print("Connected successfully!")

conn.close()