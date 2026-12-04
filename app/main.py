
from fastapi import FastAPI

from app.database import engine, Base
from app import models
from app.routers import employees, agent

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Employee Management API",
    description="Employee CRUD Operations using FastAPI and MySQL",
    version="1.0.0"
)

# Register employee router
app.include_router(employees.router)
app.include_router(agent.router)


@app.get("/")
def home():
    return {
        "message": "Employee Management API is running!"
    }


