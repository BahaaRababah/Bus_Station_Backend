# Bus Station Backend

## Project Overview

Bus Station Backend is a backend system developed using FastAPI and PostgreSQL to manage bus station operations.

The system provides APIs for managing buses, drivers, routes, stops, trips, and bookings.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- Psycopg
- Pydantic

## Database Tables

The project includes the following tables:

- Buses
- Drivers
- Routes
- Stops
- Route Stops
- Trips
- Bookings

## Database ERD

The following diagram illustrates the database structure,
including tables, primary keys, foreign keys, and relationships.

![Bus Station ERD](Bus_Station_ERD.png)

## Project Structure

```text
Bus_Station_Backend/
│
├── app/
│   ├── controllers/
│   ├── dto/
│   ├── middlewares/
│   ├── models/
│   ├── services/
│   ├── main.py
│   └── sql_database.py
│
├── .gitignore
└── README.md
```

## Main Features

- Manage buses.
- Manage drivers.
- Manage routes and stops.
- Manage trips.
- Manage passenger bookings.
- Validate input data.
- Handle API errors.

## Running the Project

Install the required dependencies, configure the PostgreSQL database connection, and run the application using:

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, open:

`http://127.0.0.1:8000/docs`

## Author

Bahaa Rababah
