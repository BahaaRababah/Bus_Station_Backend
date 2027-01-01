
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from psycopg import IntegrityError

from app.dto.dto import (
    BusDTO,
    DriverDTO,
    RouteDTO,
    StopDTO,
    RouteStopDTO,
    TripDTO,
    BookingDTO
)

from app.controllers import controller
from app.models import model


app = FastAPI(title="Bus Station Management System")


# Create database tables when the application starts

@app.on_event("startup")
def startup():
    model.create_buses_table()
    model.create_drivers_table()
    model.create_routes_table()
    model.create_stops_table()
    model.create_route_stops_table()
    model.create_trips_table()
    model.create_bookings_table()


# Error handlers

@app.exception_handler(IntegrityError)
def handle_database_error(request, error):
    return JSONResponse(
        status_code=409,
        content={
            "detail": "Database conflict. The data may already exist or be linked to another record."
        }
    )


@app.exception_handler(ValueError)
def handle_validation_error(request, error):
    return JSONResponse(
        status_code=400,
        content={"detail": str(error)}
    )


# Check if an update or delete operation succeeded

def check_result(result, item_name):
    if not result:
        raise HTTPException(
            status_code=404,
            detail=f"{item_name} not found"
        )


# Home

@app.get("/")
def home():
    return {
        "message": "Welcome to Bus Station Management System"
    }


# Buses

@app.post("/buses/", status_code=201)
def add_bus(bus: BusDTO):
    controller.add_bus_controller(
        bus.plate_number,
        bus.capacity,
        bus.bus_model
    )

    return {"message": "Bus added successfully"}


@app.get("/buses/")
def get_all_buses():
    return controller.get_all_buses_controller()


@app.put("/buses/{bus_id}")
def update_bus_capacity(bus_id: int, new_capacity: int):
    result = controller.update_bus_capacity_controller(
        bus_id, new_capacity
    )

    check_result(result, "Bus")

    return {"message": "Bus capacity updated successfully"}


@app.delete("/buses/{bus_id}")
def delete_bus(bus_id: int):
    result = controller.delete_bus_controller(bus_id)

    check_result(result, "Bus")

    return {"message": "Bus deleted successfully"}


# Drivers

@app.post("/drivers/", status_code=201)
def add_driver(driver: DriverDTO):
    controller.add_driver_controller(
        driver.full_name,
        driver.phone_number,
        driver.license_number
    )

    return {"message": "Driver added successfully"}


@app.get("/drivers/")
def get_all_drivers():
    return controller.get_all_drivers_controller()


@app.put("/drivers/{driver_id}")
def update_driver_status(driver_id: int, new_status: str):
    result = controller.update_driver_status_controller(
        driver_id, new_status
    )

    check_result(result, "Driver")

    return {"message": "Driver status updated successfully"}


@app.delete("/drivers/{driver_id}")
def delete_driver(driver_id: int):
    result = controller.delete_driver_controller(driver_id)

    check_result(result, "Driver")

    return {"message": "Driver deleted successfully"}


# Routes

@app.post("/routes/", status_code=201)
def add_route(route: RouteDTO):
    controller.add_route_controller(
        route.route_name,
        route.start_location,
        route.end_location,
        route.distance_km
    )

    return {"message": "Route added successfully"}


@app.get("/routes/")
def get_all_routes():
    return controller.get_all_routes_controller()


@app.put("/routes/{route_id}")
def update_route_status(route_id: int, new_status: str):
    result = controller.update_route_status_controller(
        route_id, new_status
    )

    check_result(result, "Route")

    return {"message": "Route status updated successfully"}


@app.delete("/routes/{route_id}")
def delete_route(route_id: int):
    result = controller.delete_route_controller(route_id)

    check_result(result, "Route")

    return {"message": "Route deleted successfully"}


# Stops

@app.post("/stops/", status_code=201)
def add_stop(stop: StopDTO):
    controller.add_stop_controller(
        stop.stop_name,
        stop.location
    )

    return {"message": "Stop added successfully"}


@app.get("/stops/")
def get_all_stops():
    return controller.get_all_stops_controller()


@app.delete("/stops/{stop_id}")
def delete_stop(stop_id: int):
    result = controller.delete_stop_controller(stop_id)

    check_result(result, "Stop")

    return {"message": "Stop deleted successfully"}


# Route Stops

@app.post("/route-stops/", status_code=201)
def add_route_stop(route_stop: RouteStopDTO):
    controller.add_route_stop_controller(
        route_stop.route_id,
        route_stop.stop_id,
        route_stop.stop_order
    )

    return {"message": "Route stop added successfully"}


@app.get("/route-stops/")
def get_all_route_stops():
    return controller.get_all_route_stops_controller()


@app.delete("/route-stops/{route_id}/{stop_id}")
def delete_route_stop(route_id: int, stop_id: int):
    result = controller.delete_route_stop_controller(
        route_id, stop_id
    )

    check_result(result, "Route stop")

    return {"message": "Route stop deleted successfully"}


# Trips

@app.post("/trips/", status_code=201)
def add_trip(trip: TripDTO):
    controller.add_trip_controller(
        trip.bus_id,
        trip.driver_id,
        trip.route_id,
        trip.departure_time,
        trip.arrival_time
    )

    return {"message": "Trip added successfully"}


@app.get("/trips/")
def get_all_trips():
    return controller.get_all_trips_controller()


@app.put("/trips/{trip_id}")
def update_trip_status(trip_id: int, new_status: str):
    result = controller.update_trip_status_controller(
        trip_id, new_status
    )

    check_result(result, "Trip")

    return {"message": "Trip status updated successfully"}


@app.delete("/trips/{trip_id}")
def delete_trip(trip_id: int):
    result = controller.delete_trip_controller(trip_id)

    check_result(result, "Trip")

    return {"message": "Trip deleted successfully"}


# Bookings

@app.post("/bookings/", status_code=201)
def add_booking(booking: BookingDTO):
    try:
        controller.add_booking_controller(
            booking.trip_id,
            booking.passenger_name,
            booking.passenger_phone,
            booking.seat_number
        )

    except ValueError as error:
        raise HTTPException(
            status_code=409,
            detail=str(error)
        )

    return {"message": "Booking added successfully"}


@app.get("/bookings/")
def get_all_bookings():
    return controller.get_all_bookings_controller()


@app.put("/bookings/{booking_id}")
def update_booking_status(booking_id: int, new_status: str):
    result = controller.update_booking_status_controller(
        booking_id, new_status
    )

    check_result(result, "Booking")

    return {"message": "Booking status updated successfully"}


@app.delete("/bookings/{booking_id}")
def delete_booking(booking_id: int):
    result = controller.delete_booking_controller(booking_id)

    check_result(result, "Booking")

    return {"message": "Booking deleted successfully"
    }
