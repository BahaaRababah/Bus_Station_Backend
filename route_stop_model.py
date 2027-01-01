
from app.sql_database import get_connection


def create_route_stops_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS route_stops (
            route_id INT NOT NULL REFERENCES routes(route_id) ON DELETE CASCADE,
            stop_id INT NOT NULL REFERENCES stops(stop_id) ON DELETE CASCADE,
            stop_order INT NOT NULL CHECK (stop_order > 0),

            PRIMARY KEY (route_id, stop_id),
            UNIQUE (route_id, stop_order)
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_route_stop(route_id, stop_id, stop_order):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO route_stops (route_id, stop_id, stop_order)
        VALUES (%s, %s, %s);
    """, (route_id, stop_id, stop_order))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_route_stops():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT route_id, stop_id, stop_order
        FROM route_stops
        ORDER BY route_id, stop_order;
    """)

    route_stops = cursor.fetchall()
    result = []

    for item in route_stops:
        result.append({
            "route_id": item[0],
            "stop_id": item[1],
            "stop_order": item[2]
        })

    cursor.close()
    connection.close()

    return result


def delete_route_stop(route_id, stop_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM route_stops
        WHERE route_id = %s AND stop_id = %s;
    """, (route_id, stop_id))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
