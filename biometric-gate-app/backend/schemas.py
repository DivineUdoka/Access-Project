
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str
    role: str = "guard"

class UserLogin(BaseModel):
    username: str
    password: str

class UserOut(BaseModel):
    id: int
    username: str
    role: str
    class Config:
        orm_mode = True

class PersonCreate(BaseModel):
    full_name: str
    matric_no: Optional[str] = None
    category: str = "student"

class PersonOut(BaseModel):
    id: int
    full_name: str
    matric_no: Optional[str]
    category: str
    created_at: datetime
    class Config:
        orm_mode = True

class VerifyResult(BaseModel):
    matched: bool
    person_id: Optional[int]
    full_name: Optional[str]
    similarity_score: float
    decision: str
    timestamp: datetime

class LogOut(BaseModel):
    id: int
    timestamp: datetime
    gate: str
    decision: str
    similarity_score: float
    operator: str
    note: str
    person: Optional[PersonOut]
    class Config:
        orm_mode = True
