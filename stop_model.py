
from app.sql_database import get_connection


def create_stops_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stops (
            stop_id SERIAL PRIMARY KEY,
            stop_name VARCHAR(100) NOT NULL,
            location VARCHAR(150) NOT NULL
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_stop(stop_name, location):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO stops (stop_name, location)
        VALUES (%s, %s);
    """, (stop_name, location))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_stops():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM stops;")
    stops = cursor.fetchall()

    result = []

    for stop in stops:
        result.append({
            "stop_id": stop[0],
            "stop_name": stop[1],
            "location": stop[2]
        })

    cursor.close()
    connection.close()

    return result


def delete_stop(stop_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM stops
        WHERE stop_id = %s;
    """, (stop_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
