# User Provisioning System - Backend

A FastAPI backend for user provisioning with company, role, and application management.

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── core/                   # Core configuration and database
│   │   ├── __init__.py
│   │   ├── config.py          # Application settings
│   │   └── database.py        # Database configuration
│   ├── api/                   # API layer
│   │   ├── __init__.py
│   │   ├── deps.py           # Dependencies
│   │   └── v1/               # API version 1
│   │       ├── __init__.py
│   │       ├── api.py        # Main API router
│   │       └── endpoints/    # API endpoints
│   │           ├── __init__.py
│   │           ├── users.py
│   │           ├── companies.py
│   │           ├── roles.py
│   │           └── applications.py
│   ├── models/               # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── models.py
│   ├── schemas/              # Pydantic schemas
│   │   ├── __init__.py
│   │   └── schemas.py
│   └── crud/                 # Database operations
│       ├── __init__.py
│       └── crud.py
├── requirements.txt
├── Dockerfile
└── Dockerfile.dev
```

## API Endpoints

### Base URL: `/api/v1`

#### Users
- `GET /users` - Get all users (with pagination)
- `POST /users` - Create a new user
- `GET /users/{user_id}` - Get a specific user
- `PUT /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user

#### Companies
- `GET /companies` - Get all companies

#### Roles
- `GET /roles` - Get all roles

#### Applications
- `GET /applications` - Get all applications

#### Health Check
- `GET /health` - Health check endpoint

## Running the Application

### Development
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker
```bash
docker build -t user-provisioning-backend .
docker run -p 8000:8000 user-provisioning-backend
```

## Features

- **User Management**: Create, read, update, and delete users
- **Company Management**: Manage companies and their subscriptions
- **Role Management**: Assign roles to users
- **Application Access**: Control user access to applications
- **Health Monitoring**: Comprehensive health check endpoint
- **Auto-seeding**: Automatic data seeding on startup
- **RESTful API**: Standard REST conventions
- **Database Integration**: SQLAlchemy with PostgreSQL/SQLite support

## Configuration

Environment variables can be set in a `.env` file:

```env
DATABASE_URL=sqlite:///./provisioning.db
API_V1_STR=/api/v1
PROJECT_NAME=User Provisioning System
VERSION=1.0.0
```

## Database

The application uses SQLAlchemy with support for:
- PostgreSQL (production)
- SQLite (development)

Database tables are automatically created on startup, and sample data is seeded if the database is empty. 