
from sqlalchemy import Column, Integer, String, DateTime, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(String, default="guard")  # "admin" | "guard"

class Person(Base):
    __tablename__ = "people"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True, nullable=False)
    matric_no = Column(String, index=True, nullable=True)  # or staff ID
    category = Column(String, default="student")  # student | staff | visitor
    fingerprint_template = Column(String, nullable=False)  # base64/hex from device SDK
    created_at = Column(DateTime, default=datetime.utcnow)

class AccessLog(Base):
    __tablename__ = "access_logs"
    id = Column(Integer, primary_key=True, index=True)
    person_id = Column(Integer, ForeignKey("people.id"), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    gate = Column(String, default="Main Gate")
    decision = Column(String, default="DENY")  # ALLOW | DENY
    similarity_score = Column(Float, default=0.0)
    operator = Column(String, default="system")  # username of the guard
    note = Column(String, default="")

    person = relationship("Person")
