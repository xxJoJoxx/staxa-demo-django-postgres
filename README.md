# Staxa Demo: Django + PostgreSQL

A fullstack contact manager application built with **Django 5** and **PostgreSQL 16**. This is a demo/starter template designed for deployment on the [Staxa](https://staxa.dev) PaaS platform.

## Tech Stack

- **Framework**: Django 5
- **Runtime**: Python 3.12
- **Database**: PostgreSQL 16
- **Server**: Gunicorn
- **ORM**: Django ORM (built-in)

## Features

- Full CRUD for contacts (name, email, phone, notes)
- Server-rendered templates with clean, responsive UI
- Health check endpoint (`/healthz/`) with DB connectivity verification
- Auto-migration and seed data on startup
- Dockerized for production deployment

## Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DATABASE_URL` | Yes | — | PostgreSQL connection string |
| `SECRET_KEY` | No | (insecure default) | Django secret key |
| `DEBUG` | No | `false` | Enable Django debug mode |

## Local Development

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
export DATABASE_URL="postgresql://postgres:postgres@localhost:5432/django_postgres"

# Run migrations and seed data
python manage.py migrate
python manage.py seed

# Start the development server
python manage.py runserver 0.0.0.0:8000
```

## Run with Docker

```bash
docker build -t staxa-demo-django-postgres .
docker run -e DATABASE_URL="postgresql://postgres:postgres@host.docker.internal:5432/django_postgres" -p 8000:8000 staxa-demo-django-postgres
```

## Deployment on Staxa

This app is designed for deployment on Staxa. The platform will:
- Build the Docker image using the included `Dockerfile`
- Inject `DATABASE_URL` as an environment variable
- Route traffic to port 8000

No additional configuration is required.
