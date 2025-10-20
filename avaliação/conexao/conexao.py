import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="3306",
        user="root",
        password="mysql123",
        database="EER_midia"
    )