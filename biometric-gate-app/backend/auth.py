
from fastapi import Depends, HTTPException, Header
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from .database import SessionLocal
from .models import User
from typing import Optional

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# super-lightweight token system for local use
# clients send "X-API-KEY: <username>:<plaintext_password>"
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(password: str, password_hash: str):
    return pwd_context.verify(password, password_hash)

def require_api_key(x_api_key: Optional[str] = Header(None), db: Session = Depends(get_db)) -> User:
    if not x_api_key or ":" not in x_api_key:
        raise HTTPException(status_code=401, detail="Missing or invalid X-API-KEY")
    username, plaintext = x_api_key.split(":", 1)
    user = db.query(User).filter(User.username == username).first()
    if not user or not verify_password(plaintext, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return user
