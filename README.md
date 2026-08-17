# Restaurant Reservation System

This is a Django-based web application for managing restaurant reservations, customers, tables, and payments.

## Features

- **Customer Management**: Keep track of customer information including names, emails, and phone numbers.
- **Table Management**: Manage restaurant tables, capacities, locations, and categories (e.g., indoor, outdoor).
- **Reservation Management**: Create, update, cancel, and view reservations for specific customers and tables. Includes tracking for guests count, dates, and times.
- **Reservation Status**: Track the status of a reservation (e.g., Pending, Confirmed, Cancelled).
- **Payments**: Manage payments for reservations, including payment methods and transaction references.
- **Audit Logging**: Automatically logs actions performed on reservations (e.g., created, updated, cancelled).

## Technologies Used

- **Django 6.1**: The core backend web framework used.
- **SQLite3**: The default database used for local development.

## Project Structure

- `reservation_app/`: Contains the main Django app which defines models, views, forms, and templates for the reservation system.
  - `models.py`: Defines the database schema (Customer, Table, Reservation, Payment, etc.).
  - `views.py`: Contains the logic for rendering the UI and processing requests.
  - `forms.py`: Django forms for creating and editing models.
- `reservation_system/`: The Django project configuration folder.
  - `settings.py`: Contains the project settings and configurations.
  - `urls.py`: Defines the URL routing for the project.

## Setup Instructions

1. Ensure you have Python installed.
2. Install Django (if not already installed).
3. Run migrations to set up the database:
   ```bash
   python manage.py migrate
   ```
4. Start the development server:
   ```bash
   python manage.py runserver
   ```
5. Access the application in your browser at `http://127.0.0.1:8000/`.
