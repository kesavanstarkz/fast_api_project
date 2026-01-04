from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from jose import jwt
from .config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(password: str, hashed: str) -> bool:
    return pwd_context.verify(password, hashed)

def create_access_token(data: dict):
    to_encode = data.copy()
    # Use timezone-aware datetime
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # JWT exp must be a numeric timestamp (seconds since epoch)
    exp_timestamp = int(expire.timestamp())
    to_encode.update({"exp": exp_timestamp})
    
    # Also add issued at time for reference
    to_encode.update({"iat": int(now.timestamp())})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
