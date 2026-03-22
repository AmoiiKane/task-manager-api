from fastapi import FastAPI
from app.database import engine, Base
from app.routers import users, tasks

# Create all database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Manager API",
    description="A REST API for managing tasks with JWT authentication",
    version="1.0.0"
)

# Register routers
app.include_router(users.router, tags=["Authentication"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])

@app.get("/")
def root():
    return {"message": "Task Manager API is running"}
