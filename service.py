
from app.models import model


# Buses

def add_bus_service(plate_number, capacity, bus_model):
    return model.add_bus(plate_number, capacity, bus_model)


def get_all_buses_service():
    return model.get_all_buses()


def update_bus_capacity_service(bus_id, new_capacity):
    return model.update_bus_capacity(bus_id, new_capacity)


def delete_bus_service(bus_id):
    return model.delete_bus(bus_id)


# Drivers

def add_driver_service(full_name, phone_number, license_number):
    return model.add_driver(full_name, phone_number, license_number)


def get_all_drivers_service():
    return model.get_all_drivers()


def update_driver_status_service(driver_id, new_status):
    return model.update_driver_status(driver_id, new_status)


def delete_driver_service(driver_id):
    return model.delete_driver(driver_id)


# Routes

def add_route_service(route_name, start_location, end_location, distance_km):
    return model.add_route(
        route_name, start_location, end_location, distance_km
    )


def get_all_routes_service():
    return model.get_all_routes()


def update_route_status_service(route_id, new_status):
    return model.update_route_status(route_id, new_status)


def delete_route_service(route_id):
    return model.delete_route(route_id)


# Stops

def add_stop_service(stop_name, location):
    return model.add_stop(stop_name, location)


def get_all_stops_service():
    return model.get_all_stops()


def delete_stop_service(stop_id):
    return model.delete_stop(stop_id)


# Route Stops

def add_route_stop_service(route_id, stop_id, stop_order):
    return model.add_route_stop(route_id, stop_id, stop_order)


def get_all_route_stops_service():
    return model.get_all_route_stops()


def delete_route_stop_service(route_id, stop_id):
    return model.delete_route_stop(route_id, stop_id)


# Trips

def add_trip_service(bus_id, driver_id, route_id, departure_time, arrival_time):
    return model.add_trip(
        bus_id, driver_id, route_id, departure_time, arrival_time
    )


def get_all_trips_service():
    return model.get_all_trips()


def update_trip_status_service(trip_id, new_status):
    return model.update_trip_status(trip_id, new_status)


def delete_trip_service(trip_id):
    return model.delete_trip(trip_id)


# Bookings

def add_booking_service(trip_id, passenger_name, passenger_phone, seat_number):
    return model.add_booking(
        trip_id, passenger_name, passenger_phone, seat_number
    )


def get_all_bookings_service():
    return model.get_all_bookings()


def update_booking_status_service(booking_id, new_status):
    return model.update_booking_status(booking_id, new_status)


def delete_booking_service(booking_id):
    return model.delete_booking(booking_id)
