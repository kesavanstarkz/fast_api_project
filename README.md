# FastAPI User Web App

A modern, interactive web application built with FastAPI featuring user authentication, CRUD operations, and request logging.

## Features

- 🔐 User Authentication (OAuth2 with JWT)
- 👥 User Management (Create, Read users)
- 📊 Interactive Dashboard
- 🎨 Modern, Responsive UI
- 📝 Request Logging Middleware
- 🔒 Secure Password Hashing (bcrypt)

## Prerequisites

- Python 3.10+
- PostgreSQL database
- pip (Python package manager)

## Installation

### 1. Install Dependencies

```bash
# Activate your virtual environment (if using one)
# Windows:
fastapi_venv\Scripts\activate

# Linux/Mac:
source fastapi_venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

### 2. Database Setup

1. Make sure PostgreSQL is running
2. Create a database named `fastapi_db`:
   ```sql
   CREATE DATABASE fastapi_db;
   ```
3. Update database credentials in `app/database.py` if needed:
   ```python
   DATABASE_URL = "postgresql://postgres:admin@localhost:5432/fastapi_db"
   ```

## Running the Application

### Option 1: Using the run script

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

### Option 2: Using uvicorn directly

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will be available at: **http://localhost:8000**

## Usage

1. **Register a new user**: Navigate to `/register` or click "Register" on the login page
2. **Login**: Use your credentials to login at `/`
3. **Dashboard**: After login, you'll be redirected to the dashboard
4. **View Users**: Click "View All Users" to see all registered users
5. **Logout**: Click "Logout" to end your session

## API Endpoints

- `GET /` - Login page
- `GET /register` - Registration page
- `GET /dashboard` - User dashboard
- `GET /users-ui` - Users list page
- `POST /login` - Login endpoint (OAuth2)
- `POST /users/` - Create new user
- `GET /users/me` - Get current user info
- `GET /users` - Get all users (requires authentication)

## Project Structure

```
fastapi-user-webapp/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection
│   ├── models.py            # SQLAlchemy models
│   ├── schemas.py           # Pydantic schemas
│   ├── auth.py              # Authentication utilities
│   ├── logging_middleware.py # Request logging middleware
│   ├── routers/             # API routers
│   │   ├── auth.py
│   │   └── users.py
│   ├── static/              # Static files (CSS)
│   │   └── style.css
│   └── templates/           # HTML templates
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       └── users.html
├── requirements.txt
├── run.bat                  # Windows run script
├── run.sh                   # Linux/Mac run script
└── README.md
```

## Technologies Used

- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL** - Database
- **Jinja2** - Template engine
- **JWT** - Token-based authentication
- **bcrypt** - Password hashing
- **Uvicorn** - ASGI server

## Security Notes

⚠️ **Important**: The `SECRET_KEY` in `app/config.py` is set to a default value for development. In production, you should:

1. Use environment variables for sensitive data
2. Generate a strong, random SECRET_KEY
3. Enable HTTPS
4. Use proper CORS settings
5. Implement rate limiting

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Verify database credentials in `app/database.py`
- Check if the database `fastapi_db` exists

### Import Errors
- Make sure all packages are installed: `pip install -r requirements.txt`
- Verify you're using the correct Python environment

### Port Already in Use
- Change the port in the run command: `--port 8001`
- Or stop the process using port 8000

## License

This project is open source and available for educational purposes.

