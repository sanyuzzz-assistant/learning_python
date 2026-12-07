import mysql.connector

con = mysql.connector.connect(
    user="root",
    password="guddi",
    host="localhost",
    port=3306
)

print(con)
cur=con.cursor()
q="create database fortune"
cur.execute(q)
cur.close()
con.close()
