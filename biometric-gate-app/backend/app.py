
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from .database import Base, engine, SessionLocal
from .models import User, Person, AccessLog
from .schemas import UserCreate, UserLogin, UserOut, PersonCreate, PersonOut, VerifyResult, LogOut
from .auth import get_db, create_password_hash, verify_password, require_api_key
from .device_bridge import capture_template, compare_templates
from .decision import decide, DEFAULT_THRESHOLD

Base.metadata.create_all(bind=engine)

app = FastAPI(title="EKSU Biometric Gate - Local API")

@app.get("/health")
def health():
    return {"status": "ok", "time": datetime.utcnow().isoformat()}

# --- User management ---
@app.post("/users", response_model=UserOut)
def create_user(payload: UserCreate, db: Session = Depends(get_db), user: User = Depends(require_api_key)):
    # Only admin can create users
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can create users")
    if db.query(User).filter(User.username == payload.username).first():
        raise HTTPException(status_code=400, detail="Username already exists")
    new_user = User(username=payload.username, password_hash=create_password_hash(payload.password), role=payload.role)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post("/auth/bootstrap", response_model=UserOut)
def bootstrap_admin(payload: UserCreate, db: Session = Depends(get_db)):
    # Creates the first admin if none exists. No auth required once.
    if db.query(User).count() > 0:
        raise HTTPException(status_code=400, detail="Users already exist")
    new_user = User(username=payload.username, password_hash=create_password_hash(payload.password), role="admin")
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# --- Enrollment ---
@app.post("/enroll", response_model=PersonOut)
def enroll_person(payload: PersonCreate, db: Session = Depends(get_db), user: User = Depends(require_api_key)):
    template = capture_template()  # from device (simulated here)
    person = Person(full_name=payload.full_name, matric_no=payload.matric_no, category=payload.category, fingerprint_template=template)
    db.add(person)
    db.commit()
    db.refresh(person)

    # Log enrollment as ALLOW (administrative event)
    log = AccessLog(person_id=person.id, gate="Enrollment", decision="ALLOW", similarity_score=1.0, operator=user.username, note="Enrollment")
    db.add(log)
    db.commit()

    return person

# --- Verification ---
@app.post("/verify", response_model=VerifyResult)
def verify(db: Session = Depends(get_db), user: User = Depends(require_api_key)):
    captured = capture_template()
    # Find best match
    best_score = 0.0
    best_person: Optional[Person] = None

    for p in db.query(Person).all():
        score = compare_templates(captured, p.fingerprint_template)
        if score > best_score:
            best_score = score
            best_person = p

    decision = decide(best_score)

    log = AccessLog(
        person_id=best_person.id if best_person else None,
        gate="Main Gate",
        decision=decision,
        similarity_score=best_score,
        operator=user.username,
        note="verify"
    )
    db.add(log)
    db.commit()
    return {
        "matched": best_person is not None,
        "person_id": best_person.id if best_person else None,
        "full_name": best_person.full_name if best_person else None,
        "similarity_score": best_score,
        "decision": decision,
        "timestamp": datetime.utcnow()
    }

# --- Lists ---
@app.get("/people", response_model=List[PersonOut])
def list_people(db: Session = Depends(get_db), user: User = Depends(require_api_key)):
    return db.query(Person).order_by(Person.created_at.desc()).all()

@app.get("/logs", response_model=List[LogOut])
def list_logs(limit: int = 50, db: Session = Depends(get_db), user: User = Depends(require_api_key)):
    return db.query(AccessLog).order_by(AccessLog.timestamp.desc()).limit(limit).all()
