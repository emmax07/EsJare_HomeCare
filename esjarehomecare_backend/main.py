from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import User, Request

# ✅ IMPORTANT: This MUST run AFTER importing models
print("Initializing SQLite database...")
Base.metadata.create_all(bind=engine)
print("Database ready!")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# fake caregivers (for now)
caregivers = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Sarah"}
]


# =========================
# HOME
# =========================
@app.get("/")
def home():
    return {"status": "API running"}


# =========================
# REGISTER
# =========================
@app.post("/register")
def register(data: dict, db: Session = Depends(get_db)):

    if data["password"] != data["confirm_password"]:
        return {"error": "Passwords do not match"}

    existing = db.query(User).filter(User.email == data["email"]).first()
    if existing:
        return {"error": "User already exists"}

    user = User(
        email=data["email"],
        password=data["password"],
        role=data["role"]
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# =========================
# LOGIN
# =========================
@app.post("/login")
def login(data: dict, db: Session = Depends(get_db)):

    user = db.query(User).filter(
        User.email == data["email"],
        User.password == data["password"]
    ).first()

    if not user:
        return {"error": "Invalid credentials"}

    return user


# =========================
# CREATE REQUEST
# =========================
@app.post("/request")
def create_request(data: dict, db: Session = Depends(get_db)):

    req = Request(
        user_id=data["user_id"],
        service=data["service"],
        address=data["address"],
        status="pending"
    )

    db.add(req)
    db.commit()
    db.refresh(req)

    return req


# =========================
# ASSIGN CAREGIVER
# =========================
@app.post("/assign/{request_id}")
def assign(request_id: int, db: Session = Depends(get_db)):

    req = db.query(Request).filter(Request.id == request_id).first()

    if not req:
        return {"error": "Request not found"}

    caregiver = caregivers[request_id % len(caregivers)]

    req.caregiver = caregiver["name"]
    req.status = "assigned"

    db.commit()
    db.refresh(req)

    return req


# =========================
# DEBUG ENDPOINTS
# =========================
@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()


@app.get("/requests")
def get_requests(db: Session = Depends(get_db)):
    return db.query(Request).all()