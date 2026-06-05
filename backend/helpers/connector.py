import os
import mysql.connector

def db():
    try:
        connection = mysql.connector.connect(
            host=os.environ.get("DB_HOST", "db"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", "password"),
            database=os.environ.get("DB_NAME", "travel_destinations")
        )
        cursor = connection.cursor(dictionary=True)
        return connection, cursor
    except Exception as e:
        raise Exception("Database under maintenance")
