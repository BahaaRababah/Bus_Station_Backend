
from app.sql_database import get_connection


def create_trips_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS trips (
            trip_id SERIAL PRIMARY KEY,

            bus_id INT NOT NULL REFERENCES buses(bus_id),
            driver_id INT NOT NULL REFERENCES drivers(driver_id),
            route_id INT NOT NULL REFERENCES routes(route_id),

            departure_time TIMESTAMP NOT NULL,
            arrival_time TIMESTAMP NOT NULL,

            status VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
                CHECK (status IN ('Scheduled', 'Completed', 'Cancelled')),

            CHECK (arrival_time > departure_time)
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_trip(bus_id, driver_id, route_id, departure_time, arrival_time):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO trips (
            bus_id, driver_id, route_id,
            departure_time, arrival_time
        )
        VALUES (%s, %s, %s, %s, %s);
    """, (bus_id, driver_id, route_id, departure_time, arrival_time))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_trips():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT trip_id, bus_id, driver_id, route_id,
               departure_time, arrival_time, status
        FROM trips
        ORDER BY trip_id;
    """)

    trips = cursor.fetchall()
    result = []

    for trip in trips:
        result.append({
            "trip_id": trip[0],
            "bus_id": trip[1],
            "driver_id": trip[2],
            "route_id": trip[3],
            "departure_time": trip[4],
            "arrival_time": trip[5],
            "status": trip[6]
        })

    cursor.close()
    connection.close()

    return result


def update_trip_status(trip_id, new_status):
    if new_status not in ("Scheduled", "Completed", "Cancelled"):
        raise ValueError("Invalid trip status")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE trips
        SET status = %s
        WHERE trip_id = %s;
    """, (new_status, trip_id))

    updated = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return updated


def delete_trip(trip_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM trips
        WHERE trip_id = %s;
    """, (trip_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
