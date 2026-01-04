@echo off
echo Starting FastAPI User Web App...
echo.
echo Make sure PostgreSQL is running and the database is created!
echo Database URL: postgresql://postgres:admin@localhost:5432/fastapi_db
echo.
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
pause

