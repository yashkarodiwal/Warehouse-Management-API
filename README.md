# Warehouse Management System — Backend

## 1. Overview

This repository contains the backend API for the Warehouse Management System.

The backend is built using Python, Django, and Django REST Framework. It provides APIs for authentication, warehouse operations, shuttle status, occupancy statistics, and user management.

## 2. Technology Stack

- Python 3.15.2 (version used during development)
- Django
- Django REST Framework
- Django REST Framework Simple JWT
- SQLite

## 3. Project Structure

```text
Backend/
│
├── accounts/
├── warehouse/
├── dashboard/
├── shuttle/
├── evaluation/
├── config/
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## 4. Prerequisites

- Python 3.15.2, the version used during development.
- pip
- Git

## 5. Installation

Clone the backend repository:

```bash
git clone <BACKEND_REPOSITORY_URL>
cd Backend
```

Create and activate a virtual environment.

### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 6. Environment Variables

Create a `.env` file in the Backend root directory.

Example:

```env
SECRET_KEY=replace-with-a-local-secret-key
DEBUG=True

EVAL_ADMIN_USERNAME=demo_admin
EVAL_ADMIN_PASSWORD=replace-with-a-local-password

EVAL_AUDITOR_USERNAME=demo_auditor
EVAL_AUDITOR_PASSWORD=replace-with-a-local-password

EVAL_TECHNICIAN_USERNAME=demo_technician
EVAL_TECHNICIAN_PASSWORD=replace-with-a-local-password
```

The demo credentials above are placeholders. Use separate disposable passwords for local testing.

Do not commit `.env` or real credentials to GitHub.

### Database Configuration

The application uses SQLite for local development and evaluation.

Set `SQLITE_PATH` to use a specific SQLite database file when required by the evaluation environment.

## 7. Database Setup

Apply database migrations:

```bash
python manage.py migrate --noinput
```

Initialize demo accounts, warehouse locations, shuttle information, and sample occupancy history:

```bash
python manage.py seed_demo
```

The `seed_demo` command reads the demo account credentials from environment variables.

It uses update-or-create behavior for demo accounts and initializes the warehouse and sample history without duplicating existing demo records on repeated runs.

## 8. Running the Backend

Start the development server:

```bash
python manage.py runserver 127.0.0.1:8000 --noreload
```

The API will be available at:

```text
http://127.0.0.1:8000/
```

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/login/` | User login |
| POST | `/api/auth/token/refresh/` | Refresh JWT access token |
| GET | `/api/auth/users/` | List users (Admin only) |
| POST | `/api/auth/users/` | Create user (Admin only) |
| PATCH | `/api/auth/users/<id>/` | Update user (Admin only) |
| GET | `/api/warehouse/locations/` | Retrieve warehouse locations |
| POST | `/api/warehouse/load/` | Load a pallet |
| POST | `/api/warehouse/unload/` | Unload a pallet |
| GET | `/api/shuttle/status/` | Retrieve shuttle status |
| GET | `/api/dashboard/summary/` | Current occupancy summary |
| GET | `/api/dashboard/history/` | Seven-day occupancy history |

Protected endpoints require a valid JWT access token.

## 10. Role-Based Access

| Operation | Admin | Auditor | Technician |
|---|---|---|---|
| View warehouse | Yes | Yes | Yes |
| Load pallets | Yes | No | Yes |
| Unload pallets | Yes | No | Yes |
| View dashboard | Yes | Yes | No |
| View shuttle status | Yes | Yes | Yes |
| Manage users | Yes | No | No |

Role restrictions are enforced by backend permission classes.

## 11. Local and Hosted Database

SQLite is used for local development and evaluation. The application supports selecting the SQLite database file through `SQLITE_PATH`.

If a different persistent relational database is used for hosted deployment, its database configuration and operational differences should be documented separately.

## 12. Known Limitations

- Shuttle hardware integration is not implemented.
- Historical occupancy records are synthetic demonstration data.
- The API uses polling-compatible endpoints rather than a real-time event-streaming system.
- The local evaluation setup uses SQLite.