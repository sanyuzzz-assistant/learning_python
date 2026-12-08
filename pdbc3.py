#inserting dynamically

import mysql.connector

con = mysql.connector.connect(
    user="root",
    password="guddi",
    host="localhost",
    port=3306,
    database="fortune"
)

en=int(input("enter employee id:"))
enm=input("enter employee name:")
esl=int(input("enter salary:"))

cur=con.cursor()
q="insert into employee(eno,ename,esal)values(%s,%s.%s)"
cur.execute(q,(en,enm,esl))
con.commit()

print("--------------------------")
q="select * from employee"
cur.execute(q)
data=cur.fetchall()
print(data)
cur.close()
con.close()