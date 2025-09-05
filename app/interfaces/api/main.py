from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.interfaces.api.routers import users
from app.infrastructure.db.session import Base, engine, get_db

app = FastAPI(title="Supabase + FastAPI (Clean Architecture)")

@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"ok": True}

app.include_router(users.router)
