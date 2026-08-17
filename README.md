# Table Reservation System (Django Backend)

**Course:** InfoSys 22 — Assignment #1
**Scope:** Backend only — `models.py`, `forms.py`, `views.py`, `urls.py`
**Excluded from this activity:** HTML templates, CSS, JavaScript, frontend styling, and deployment.

## Overview

This project implements the backend structure for a restaurant Table Reservation System, translating the provided ERD into a working Django application. It covers 7 core models, their relationships, form validation, full CRUD views, and named URL routing.

## Project Structure

```
reservation_system/          # Django project (settings, root urls)
reservation_app/             # Main application
├── models.py                # 7 data models
├── forms.py                 # ModelForms with validation
├── views.py                 # CRUD views + business logic
├── urls.py                  # App-level URL routing
├── admin.py                 # Django admin registration
└── migrations/               # Database migration history
```

## Models

| Model | Purpose | Key Relationships |
|---|---|---|
| `Customer` | Stores customer info (name, email, phone) | — |
| `TableCategory` | Groups tables by type (e.g. Indoor, Outdoor, VIP) | — |
| `Table` | An individual reservable table (number, capacity, location) | Belongs to one `TableCategory` |
| `ReservationStatus` | Lookup table for valid status values (Pending, Confirmed, Cancelled, Completed) | — |
| `Reservation` | A booking record | Belongs to one `Customer`, one `Table`, one `ReservationStatus` |
| `Payment` | Payment tied to a reservation | One-to-one with `Reservation` |
| `AuditLog` | History trail of important reservation actions | Belongs to one `Reservation` |

**Relationship summary (per ERD):**
- A Customer can have many Reservations
- A TableCategory can contain many Tables
- A Reservation is linked to exactly one Customer, one Table, and one ReservationStatus
- A Reservation can have at most one Payment
- A Reservation can have many AuditLog entries

## Forms (`forms.py`)

ModelForms are provided for all models **except `AuditLog`**, since audit records are created programmatically by the views rather than entered manually by users.

**Validation implemented:**
- Number of guests must be a positive number
- Reservation end time must be later than the start time
- Number of guests cannot exceed the selected table's capacity
- Payment amount cannot be negative

## Views (`views.py`)

Implemented as function-based views. Each model has the standard CRUD set (list, detail, create, update, delete), with the following additional logic:

- **Reservation list** — supports filtering by `?customer=<id>` and `?date=<YYYY-MM-DD>` query parameters
- **Reservation cancel** — instead of deleting the record, sets its status to `CANCELLED` (preserves history)
- **Audit logging** — an `AuditLog` entry is automatically created whenever a reservation is created, updated, or cancelled
- **Audit log list** — supports filtering by `?reservation=<id>`
- **Payment by reservation** — dedicated view to retrieve a payment linked to a specific reservation
- Invalid reservations (bad guest counts, time conflicts, capacity mismatches) are rejected at the form-validation stage before any database write occurs

## URLs (`urls.py`)

- Namespaced under `app_name = 'reservation_app'`
- All views have named routes (e.g. `reservation_app:customer_list`)
- Uses `<int:pk>` path converters for record-specific routes
- Follows the recommended URL structure, e.g.:
  - `/customers/`, `/customers/add/`, `/customers/<id>/`, `/customers/<id>/edit/`, `/customers/<id>/delete/`
  - `/reservations/<id>/cancel/` (status change, not deletion)

## Setup Instructions

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install Django
pip install django

# 3. Apply migrations
python manage.py makemigrations
python manage.py migrate

# 4. Create an admin user (optional, for testing via Django Admin)
python manage.py createsuperuser

# 5. Run the development server
python manage.py runserver
```

## Verifying the System Works

Since templates are out of scope for this assignment, visiting a URL like `/customers/` in a browser will correctly raise a `TemplateDoesNotExist` error — this confirms the URL → View → Model chain is functioning as expected.

To verify actual data handling:

1. Register models in `admin.py` and log in at `/admin/` to visually create and inspect records, **or**
2. Use the Django shell:
   ```bash
   python manage.py shell
   ```
   ```python
   from reservation_app.models import Customer
   Customer.objects.all()
   ```

## Migration Evidence

Migrations were generated and applied successfully:

```
Applying reservation_app.0001_initial... OK
```

Confirmed via:
```bash
python manage.py showmigrations
```

## Minimum Completion Standard

✅ ERD → Models → Forms → Views → URLs are fully connected
✅ Django loads with no model, migration, form, view, or URL configuration errors
❌ Templates, CSS, JavaScript, Bootstrap/Tailwind, and deployment are intentionally **not** included, per assignment scope
