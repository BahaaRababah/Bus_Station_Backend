
from app.services import service


# Buses

def add_bus_controller(plate_number, capacity, bus_model):
    return service.add_bus_service(plate_number, capacity, bus_model)


def get_all_buses_controller():
    return service.get_all_buses_service()


def update_bus_capacity_controller(bus_id, new_capacity):
    return service.update_bus_capacity_service(bus_id, new_capacity)


def delete_bus_controller(bus_id):
    return service.delete_bus_service(bus_id)


# Drivers

def add_driver_controller(full_name, phone_number, license_number):
    return service.add_driver_service(full_name, phone_number, license_number)


def get_all_drivers_controller():
    return service.get_all_drivers_service()


def update_driver_status_controller(driver_id, new_status):
    return service.update_driver_status_service(driver_id, new_status)


def delete_driver_controller(driver_id):
    return service.delete_driver_service(driver_id)


# Routes

def add_route_controller(route_name, start_location, end_location, distance_km):
    return service.add_route_service(
        route_name, start_location, end_location, distance_km
    )


def get_all_routes_controller():
    return service.get_all_routes_service()


def update_route_status_controller(route_id, new_status):
    return service.update_route_status_service(route_id, new_status)


def delete_route_controller(route_id):
    return service.delete_route_service(route_id)


# Stops

def add_stop_controller(stop_name, location):
    return service.add_stop_service(stop_name, location)


def get_all_stops_controller():
    return service.get_all_stops_service()


def delete_stop_controller(stop_id):
    return service.delete_stop_service(stop_id)


# Route Stops

def add_route_stop_controller(route_id, stop_id, stop_order):
    return service.add_route_stop_service(route_id, stop_id, stop_order)


def get_all_route_stops_controller():
    return service.get_all_route_stops_service()


def delete_route_stop_controller(route_id, stop_id):
    return service.delete_route_stop_service(route_id, stop_id)


# Trips

def add_trip_controller(bus_id, driver_id, route_id, departure_time, arrival_time):
    return service.add_trip_service(
        bus_id, driver_id, route_id, departure_time, arrival_time
    )


def get_all_trips_controller():
    return service.get_all_trips_service()


def update_trip_status_controller(trip_id, new_status):
    return service.update_trip_status_service(trip_id, new_status)


def delete_trip_controller(trip_id):
    return service.delete_trip_service(trip_id)


# Bookings

def add_booking_controller(trip_id, passenger_name, passenger_phone, seat_number):
    return service.add_booking_service(
        trip_id, passenger_name, passenger_phone, seat_number
    )


def get_all_bookings_controller():
    return service.get_all_bookings_service()


def update_booking_status_controller(booking_id, new_status):
    return service.update_booking_status_service(booking_id, new_status)


def delete_booking_controller(booking_id):
    return service.delete_booking_service(booking_id)
