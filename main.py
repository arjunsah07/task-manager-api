from fastapi import FastAPI
from database import engine
import models
from routers import users
from routers import tasks

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Task Manager API"}

app.include_router(users.router)

app.include_router(tasks.router)