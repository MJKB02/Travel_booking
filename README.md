# Travel Booking (Django)

A simple travel booking web app with user auth, listing & filtering travel options, booking with seat checks, and booking management.

## Features
- Registration, login, logout, profile update
- Travel options (Bus/Train/Flight) with filters (type, source, destination, date)
- Booking with seat availability validation & transactional safety
- View current & past bookings; cancel booking refunds seats
- Bootstrap 5 UI, responsive
- Unit tests for booking logic
- SQLite by default; optional MySQL via `.env` (Bonus)
- Ready for deployment (PythonAnywhere or AWS)

## Quick Start (Local)

```bash
# 1) Create venv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2) Install deps
pip install -r requirements.txt

# 3) (Optional) Configure .env for MySQL
cp .env.example .env
# edit .env and set DB_ENGINE=mysql + credentials

# 4) Django setup
python manage.py migrate
python manage.py loaddata bookings/fixtures/sample_data.json  # sample options
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Admin
```bash
python manage.py createsuperuser
```

# Travel_booking
