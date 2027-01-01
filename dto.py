
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict, model_validator


class BusDTO(BaseModel):
    plate_number: str = Field(min_length=1, max_length=20)
    capacity: int = Field(gt=0)
    bus_model: str = Field(min_length=1, max_length=50)


class DriverDTO(BaseModel):
    full_name: str = Field(min_length=1, max_length=100)
    phone_number: str = Field(min_length=1, max_length=20)
    license_number: str = Field(min_length=1, max_length=50)


class RouteDTO(BaseModel):
    route_name: str = Field(min_length=1, max_length=100)
    start_location: str = Field(min_length=1, max_length=100)
    end_location: str = Field(min_length=1, max_length=100)
    distance_km: float = Field(gt=0)


class StopDTO(BaseModel):
    stop_name: str = Field(min_length=1, max_length=100)
    location: str = Field(min_length=1, max_length=200)


class RouteStopDTO(BaseModel):
    route_id: int = Field(gt=0)
    stop_id: int = Field(gt=0)
    stop_order: int = Field(gt=0)


class TripDTO(BaseModel):
    bus_id: int = Field(gt=0)
    driver_id: int = Field(gt=0)
    route_id: int = Field(gt=0)
    departure_time: datetime
    arrival_time: datetime

    @model_validator(mode="after")
    def check_trip_times(self):
        if self.arrival_time <= self.departure_time:
            raise ValueError("Arrival time must be after departure time")
        return self


class BookingDTO(BaseModel):
    trip_id: int = Field(gt=0)
    passenger_name: str = Field(min_length=1, max_length=100)
    passenger_phone: str = Field(min_length=1, max_length=20)
    seat_number: int = Field(gt=0)
