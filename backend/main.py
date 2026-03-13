from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from models import User, Role
from database import engine, SessionLocal, Base, get_db

# Create tables
Base.metadata.create_all(bind=engine)

# Create default admin user if not exists
db = SessionLocal()
if not db.query(User).filter(User.username == "admin").first():
    from auth import get_password_hash
    admin_role = db.query(Role).filter(Role.name == "admin").first()
    if not admin_role:
        admin_role = Role(name="admin", permissions='["all"]')
        db.add(admin_role)
        db.commit()
    admin_user = User(username="admin", email="admin@example.com", hashed_password=get_password_hash("password"), role_id=admin_role.id)
    db.add(admin_user)
    db.commit()
db.close()

app = FastAPI(title="Automated Infrastructure Provisioning System API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "https://vigilant-space-trout-gxpp94v4693p955-5173.app.github.dev"],  # Vue.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to AIPS API"}

# Include routers here later
from auth import router as auth_router
from provisioning import router as provisioning_router
app.include_router(auth_router, prefix="/auth", tags=["authentication"])
app.include_router(provisioning_router, prefix="/provisioning", tags=["provisioning"])