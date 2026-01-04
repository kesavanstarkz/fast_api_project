from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy.exc import OperationalError
from typing import List
from jose import jwt, JWTError, ExpiredSignatureError
import logging
from ..database import SessionLocal
from ..models import Todo
from ..schemas import TodoCreate, TodoUpdate, TodoResponse
from ..config import SECRET_KEY, ALGORITHM

logger = logging.getLogger(__name__)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    """Get current authenticated user"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
        return int(user_id) if isinstance(user_id, str) else user_id
    except ExpiredSignatureError as e:
        logger.error(f"Token expired: {e}")
        raise HTTPException(status_code=401, detail="Token has expired. Please login again.")
    except (JWTError, ValueError, TypeError) as e:
        logger.error(f"JWT error: {e}")
        raise HTTPException(status_code=401, detail="Invalid authentication credentials")

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/todos", tags=["Todos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate, user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    """Create a new todo"""
    try:
        db_todo = Todo(
            title=todo.title,
            description=todo.description,
            user_id=user_id
        )
        db.add(db_todo)
        db.commit()
        db.refresh(db_todo)
        return db_todo
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error. Please try again later.")
    except Exception as e:
        logger.error(f"Error creating todo: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/", response_model=List[TodoResponse])
def get_todos(user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get all todos for the current user"""
    try:
        todos = db.query(Todo).filter(Todo.user_id == user_id).order_by(Todo.created_at.desc()).all()
        return todos
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error. Please try again later.")
    except Exception as e:
        logger.error(f"Error fetching todos: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    """Get a specific todo"""
    try:
        todo = db.query(Todo).filter(Todo.id == todo_id, Todo.user_id == user_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        return todo
    except HTTPException:
        raise
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error. Please try again later.")
    except Exception as e:
        logger.error(f"Error fetching todo: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")

@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo_update: TodoUpdate, user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    """Update a todo"""
    try:
        todo = db.query(Todo).filter(Todo.id == todo_id, Todo.user_id == user_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        if todo_update.title is not None:
            todo.title = todo_update.title
        if todo_update.description is not None:
            todo.description = todo_update.description
        if todo_update.completed is not None:
            todo.completed = todo_update.completed
        
        from datetime import datetime
        todo.updated_at = datetime.utcnow()
        
        db.commit()
        db.refresh(todo)
        return todo
    except HTTPException:
        raise
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error. Please try again later.")
    except Exception as e:
        logger.error(f"Error updating todo: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal server error")

@router.delete("/{todo_id}", status_code=204)
def delete_todo(todo_id: int, user_id: int = Depends(get_current_user), db: Session = Depends(get_db)):
    """Delete a todo"""
    try:
        todo = db.query(Todo).filter(Todo.id == todo_id, Todo.user_id == user_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        db.delete(todo)
        db.commit()
        return None
    except HTTPException:
        raise
    except OperationalError as e:
        logger.error(f"Database connection error: {e}")
        raise HTTPException(status_code=503, detail="Database connection error. Please try again later.")
    except Exception as e:
        logger.error(f"Error deleting todo: {e}")
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal server error")

