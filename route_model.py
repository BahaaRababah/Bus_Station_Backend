
from app.sql_database import get_connection


def create_routes_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS routes (
            route_id SERIAL PRIMARY KEY,
            route_name VARCHAR(100) NOT NULL,
            start_location VARCHAR(100) NOT NULL,
            end_location VARCHAR(100) NOT NULL,
            distance_km NUMERIC(8,2) NOT NULL
                CHECK (distance_km > 0),
            status VARCHAR(20) NOT NULL DEFAULT 'Active'
                CHECK (status IN ('Active', 'Inactive'))
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_route(route_name, start_location, end_location, distance_km):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO routes (route_name, start_location, end_location, distance_km)
        VALUES (%s, %s, %s, %s);
    """, (route_name, start_location, end_location, distance_km))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_routes():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM routes;")
    routes = cursor.fetchall()

    result = []

    for route in routes:
        result.append({
            "route_id": route[0],
            "route_name": route[1],
            "start_location": route[2],
            "end_location": route[3],
            "distance_km": float(route[4]),
            "status": route[5]
        })

    cursor.close()
    connection.close()

    return result


def update_route_status(route_id, new_status):
    if new_status not in ("Active", "Inactive"):
        raise ValueError("Invalid route status")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE routes
        SET status = %s
        WHERE route_id = %s;
    """, (new_status, route_id))

    updated = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return updated


def delete_route(route_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM routes
        WHERE route_id = %s;
    """, (route_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
