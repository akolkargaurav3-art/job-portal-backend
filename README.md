# Job Portal Backend API

A starter backend for a job portal built with Python, Django and Django REST Framework.

## Features
- User registration and token authentication
- Job CRUD endpoints
- Job filtering by title, location, salary range and employer email
- Django admin
- SQLite for local development

## Setup
```bash
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API
- `POST /api/register/` – create an account
- `POST /api/token/` – obtain JWT access and refresh tokens
- `POST /api/token/refresh/` – refresh access token
- `GET /api/jobs/` – list jobs (supports filters)
- `POST /api/jobs/` – create a job (authenticated)
- `GET /api/jobs/<id>/` – retrieve a job
- `PUT/PATCH /api/jobs/<id>/` – update a job (owner only)
- `DELETE /api/jobs/<id>/` – delete a job (owner only)

Example filters:
`/api/jobs/?search=python&location=Hyderabad&min_salary=10000&max_salary=50000&email=hr@example.com`

## Notes
This is a learning/demo starter. Before production use, add tests, pagination, rate limiting,
email verification, deployment settings, stronger validation, and a proper database.
