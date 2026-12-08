import mysql.connector
from mysql.connector import *

con = mysql.connector.connect(
    user="root",
    password="guddi",
    host="localhost",
    port=3306
)