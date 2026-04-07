import mysql.connector

class Database:

    def dbconnection(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="banking_new"
        )