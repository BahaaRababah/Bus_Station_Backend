
from app.sql_database import get_connection


def create_buses_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS buses (
            bus_id SERIAL PRIMARY KEY,
            plate_number VARCHAR(20) UNIQUE NOT NULL,
            capacity INT NOT NULL CHECK (capacity > 0),
            bus_model VARCHAR(50) NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'Active'
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_bus(plate_number, capacity, bus_model):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO buses (plate_number, capacity, bus_model)
        VALUES (%s, %s, %s);
    """, (plate_number, capacity, bus_model))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_buses():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM buses;")

    buses = cursor.fetchall()

    result = []

    for bus in buses:
        result.append({
            "bus_id": bus[0],
            "plate_number": bus[1],
            "capacity": bus[2],
            "bus_model": bus[3],
            "status": bus[4]
        })

    cursor.close()
    connection.close()

    return result


def update_bus_capacity(bus_id, new_capacity):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE buses
        SET capacity = %s
        WHERE bus_id = %s;
    """, (new_capacity, bus_id))

    updated = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return updated


def delete_bus(bus_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM buses
        WHERE bus_id = %s;
    """, (bus_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
