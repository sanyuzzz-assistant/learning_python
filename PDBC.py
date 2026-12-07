import mysql.connector

con = mysql.connector.connect(
    user="root",
    password="guddi",
    host="localhost",
    port=3306
)

print(con)
cur=con.cursor()
q="use company";
cur.execute(q)
q="show tables"
cur.execute(q)
for tb in cur:
    print(tb)
"""
query="show databases;"
cur.execute(query)
for db in cur:
    print(db)
    """
cur.close()
con.close()
# print(help("modules"))