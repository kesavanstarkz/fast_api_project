from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path
from .database import engine, Base
from .routers import auth, users, todos
from .logging_middleware import DBLoggingMiddleware
import logging

logger = logging.getLogger(__name__)

# Initialize database tables
def init_db():
    """Initialize database tables"""
    try:
        from .database import test_connection
        if test_connection():
            Base.metadata.create_all(bind=engine)
            logger.info("Database tables created successfully")
        else:
            logger.warning("Database connection failed. Tables will be created when database is available.")
    except Exception as e:
        logger.error(f"Error creating database tables: {e}")
        logger.warning("Application will continue, but database operations may fail.")

# Initialize database on startup
init_db()

app = FastAPI(
    title="FastAPI User Web App",
    description="User CRUD + OAuth2 + Logging",
    version="1.0"
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Mount static files
BASE_DIR = Path(__file__).resolve().parent
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

app.add_middleware(DBLoggingMiddleware)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(todos.router)

@app.get("/")
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.get("/dashboard")
def dashboard(request: Request):
    return templates.TemplateResponse("dashboard.html", {"request": request})

@app.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@app.get("/users-ui")
def users_page(request: Request):
    return templates.TemplateResponse("users.html", {"request": request})

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok", "message": "Server is running"}
