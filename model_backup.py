
from app.sql_database import get_connection
from psycopg.errors import UniqueViolation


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

    connection.commit()

    cursor.close()
    connection.close()


def delete_bus(bus_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM buses
        WHERE bus_id = %s;
    """, (bus_id,))

    connection.commit()

    cursor.close()
    connection.close()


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
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE drivers
        SET status = %s
        WHERE driver_id = %s;
    """, (new_status, driver_id))

    connection.commit()
    cursor.close()
    connection.close()


def delete_driver(driver_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM drivers
        WHERE driver_id = %s;
    """, (driver_id,))

    connection.commit()
    cursor.close()
    connection.close()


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
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE routes
        SET status = %s
        WHERE route_id = %s;
    """, (new_status, route_id))

    connection.commit()
    cursor.close()
    connection.close()


def delete_route(route_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM routes
        WHERE route_id = %s;
    """, (route_id,))

    connection.commit()
    cursor.close()
    connection.close()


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

    connection.commit()
    cursor.close()
    connection.close()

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
                CHECK (status IN ('Confirmed', 'Cancelled')),

            UNIQUE (trip_id, seat_number)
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
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE trips
        SET status = %s
        WHERE trip_id = %s;
    """, (new_status, trip_id))

    connection.commit()
    cursor.close()
    connection.close()


def delete_trip(trip_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM trips
        WHERE trip_id = %s;
    """, (trip_id,))

    connection.commit()
    cursor.close()
    connection.close()

# Bookings

def add_booking(trip_id, passenger_name, passenger_phone, seat_number):
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO bookings (
                trip_id, passenger_name, passenger_phone, seat_number
            )
            VALUES (%s, %s, %s, %s);
        """, (trip_id, passenger_name, passenger_phone, seat_number))

        connection.commit()

    except UniqueViolation:
        connection.rollback()
        raise ValueError("This seat is already booked for this trip.")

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
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE bookings
        SET status = %s
        WHERE booking_id = %s;
    """, (new_status, booking_id))

    connection.commit()
    cursor.close()
    connection.close()


def delete_booking(booking_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM bookings
        WHERE booking_id = %s;
    """, (booking_id,))

    connection.commit()
    cursor.close()
    connection.close()