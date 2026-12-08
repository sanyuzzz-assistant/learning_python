#reading data

import mysql.connector

con = mysql.connector.connect(
    user="root",
    password="guddi",
    host="localhost",
    port=3306,
    database="fortune"
)

cur=con.cursor()
q="select * from employee"
cur.execute(q)
data=cur.fetchall()
print(data)
for rec in data:
    print(rec)

cur.close()
con.close()    