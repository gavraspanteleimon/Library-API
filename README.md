# Library API

A REST API for a small library, built with Django REST Framework. Members can browse books and see their own loans. Librarians manage books, members and loans.

## Features

- Login with JWT tokens
- Member registration
- Permissions: members only read, librarians (staff users) can also create, edit and delete
- Members see only their own profile and their own loans
- Filters, search, ordering and pagination
- Interactive documentation with Swagger
- Automatic tests
- Runs in Docker with PostgreSQL, Gunicorn and Nginx

## How it works

```
Browser -> Nginx (8080) -> Gunicorn + Django (8000) -> PostgreSQL (5432)
```

Nginx serves the static files and sends every other request to Django.

## How to run it

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/).

**1. Download the project**

```powershell
git clone https://github.com/gavraspanteleimon/Library-API.git
cd Library-API
```

**2. Make your own `.env` file**

```powershell
copy .env.example .env
```

Open `.env` and change `SECRET_KEY` and `POSTGRES_PASSWORD`.

**3. Start the containers**

```powershell
docker compose up -d --build
```

**4. Prepare the database, the static files and an admin user**

```powershell
docker compose exec web python manage.py migrate
docker compose exec web python manage.py collectstatic --noinput
docker compose exec web python manage.py createsuperuser
```

**5. Open it**

- Swagger: http://localhost:8080/api/docs/
- Admin: http://localhost:8080/admin/

## Endpoints

| Address | What it does | Who can use it |
|---|---|---|
| `POST /api/register/` | Create a new member | Everyone |
| `POST /api/token/` | Log in and get a token | Everyone |
| `POST /api/token/refresh/` | Get a new access token | Everyone |
| `/api/author/` | Authors | Members read, librarians edit |
| `/api/book/` | Books | Members read, librarians edit |
| `/api/category/` | Categories | Members read, librarians edit |
| `/api/member/` | Members | Members see only themselves, librarians see and edit all |
| `/api/loan/` | Loans | Members see only their own, librarians see and edit all |

Examples:

```
GET /api/book/?search=hobbit
GET /api/loan/?is_returned=false&ordering=-loan_date
```

## Tests

```powershell
docker compose exec web python manage.py test
```

The tests check the registration, the login and the loan permissions.

## Limits

- This is a learning project. It runs locally and is not set up for production.
