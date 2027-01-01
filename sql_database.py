
import os
import psycopg


def get_connection():
    connection = psycopg.connect(
        dbname=os.getenv("DB_NAME", "bus_station_db"),
        user=os.getenv("DB_USER", "bahaa"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432")
    )

    return connection
