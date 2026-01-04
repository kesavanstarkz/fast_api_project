from starlette.middleware.base import BaseHTTPMiddleware
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import RequestLog
from jose import jwt, JWTError
from .config import SECRET_KEY, ALGORITHM
import logging

logger = logging.getLogger(__name__)

class DBLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)

        auth = request.headers.get("Authorization")
        if auth and auth.startswith("Bearer"):
            token = auth.split()[1]
            db: Session = None
            try:
                payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
                user_id = payload.get("sub")
                if user_id:
                    db = SessionLocal()
                    log = RequestLog(
                        user_id=user_id,
                        path=request.url.path,
                        method=request.method,
                        status_code=response.status_code
                    )
                    db.add(log)
                    db.commit()
            except JWTError:
                # Invalid token, skip logging
                pass
            except Exception as e:
                # Log other errors but don't break the request
                logger.error(f"Error in logging middleware: {e}")
            finally:
                if db:
                    db.close()

        return response
