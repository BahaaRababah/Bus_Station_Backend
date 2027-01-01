
from app.sql_database import get_connection
from psycopg.errors import UniqueViolation


def create_bookings_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id SERIAL PRIMARY KEY,

            trip_id INT NOT NULL REFERENCES trips(trip_id),

            passenger_name VARCHAR(100) NOT NULL,
            passenger_phone VARCHAR(20) NOT NULL,

            seat_number INT NOT NULL CHECK (seat_number > 0),

            booking_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

            status VARCHAR(20) NOT NULL DEFAULT 'Confirmed'
                CHECK (status IN ('Confirmed', 'Cancelled'))
        );
    """)

    # Remove the old constraint if it exists
    cursor.execute("""
        ALTER TABLE bookings
        DROP CONSTRAINT IF EXISTS bookings_trip_id_seat_number_key;
    """)

    # A seat can only have one confirmed booking per trip
    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_confirmed_trip_seat
        ON bookings (trip_id, seat_number)
        WHERE status = 'Confirmed';
    """)

    connection.commit()
    cursor.close()
    connection.close()


def add_booking(trip_id, passenger_name, passenger_phone, seat_number):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        if seat_number <= 0:
            raise ValueError("Seat number must be greater than zero.")

        cursor.execute("""
            SELECT buses.capacity
            FROM trips
            JOIN buses ON trips.bus_id = buses.bus_id
            WHERE trips.trip_id = %s;
        """, (trip_id,))

        trip = cursor.fetchone()

        if trip is None:
            raise ValueError("Trip does not exist.")

        capacity = trip[0]

        if seat_number > capacity:
            raise ValueError("Seat number exceeds bus capacity.")

        cursor.execute("""
            INSERT INTO bookings (
                trip_id, passenger_name, passenger_phone, seat_number
            )
            VALUES (%s, %s, %s, %s);
        """, (trip_id, passenger_name, passenger_phone, seat_number))

        connection.commit()

        return True

    except UniqueViolation:
        connection.rollback()
        raise ValueError("This seat is already booked for this trip.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def get_all_bookings():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT booking_id, trip_id, passenger_name,
               passenger_phone, seat_number, booking_date, status
        FROM bookings
        ORDER BY booking_id;
    """)

    bookings = cursor.fetchall()
    result = []

    for booking in bookings:
        result.append({
            "booking_id": booking[0],
            "trip_id": booking[1],
            "passenger_name": booking[2],
            "passenger_phone": booking[3],
            "seat_number": booking[4],
            "booking_date": booking[5],
            "status": booking[6]
        })

    cursor.close()
    connection.close()

    return result


def update_booking_status(booking_id, new_status):
    if new_status not in ("Confirmed", "Cancelled"):
        raise ValueError("Invalid booking status.")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE bookings
            SET status = %s
            WHERE booking_id = %s;
        """, (new_status, booking_id))

        updated = cursor.rowcount > 0

        connection.commit()

        return updated

    except UniqueViolation:
        connection.rollback()
        raise ValueError("This seat is already booked for this trip.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


def delete_booking(booking_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM bookings
        WHERE booking_id = %s;
    """, (booking_id,))

    deleted = cursor.rowcount > 0

    connection.commit()

    cursor.close()
    connection.close()

    return deleted
