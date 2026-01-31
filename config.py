import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="vfrfrf99", 
        database="google_play_db"
    )