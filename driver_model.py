
from app.sql_database import get_connection


def create_drivers_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS drivers (
            driver_id SERIAL PRIMARY KEY,
            full_name VARCHAR(100) NOT NULL,
            phone_number VARCHAR(20) UNIQUE NOT NULL,
            license_number VARCHAR(30) UNIQUE NOT NULL,
            status VARCHAR(20) NOT NULL DEFAULT 'Active'
                CHECK (status IN ('Active', 'Inactive'))
        );
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_driver(full_name, phone_number, license_number):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO drivers (full_name, phone_number, license_number)
        VALUES (%s, %s, %s);
    """, (full_name, phone_number, license_number))

    connection.commit()

    cursor.close()
    connection.close()

    return True


def get_all_drivers():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM drivers;")
    drivers = cursor.fetchall()

    result = []

    for driver in drivers:
        result.append({
            "driver_id": driver[0],
            "full_name": driver[1],
            "phone_number": driver[2],
            "license_number": driver[3],
            "status": driver[4]
        })

    cursor.close()
    connection.close()

    return result


def update_driver_status(driver_id, new_status):
    if new_status not in ("Active", "Inactive"):
        raise ValueError("Invalid driver status")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE drivers
        SET status = %s
        WHERE driver_id = %s;
    """, (new_status, driver_id))

    updated = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return updated


def delete_driver(driver_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM drivers
        WHERE driver_id = %s;
    """, (driver_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
