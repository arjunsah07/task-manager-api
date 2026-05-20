from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

import models
import schemas

from database import SessionLocal
from auth import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/tasks")
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = models.Task(
        title=task.title,
        description=task.description
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):

    tasks = db.query(models.Task).all()

    return tasks


@router.get("/tasks/{id}")
def single_task(id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == id
    ).first()

    return task

@router.put("/tasks/{id}")
def update_task(
    id: int,
    updated_task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == id
    )

    task.update({
        "title": updated_task.title,
        "description": updated_task.description
    })

    db.commit()

    return {"message": "Task updated"}

@router.delete("/tasks/{id}")
def delete_task(id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == id
    )

    task.delete()

    db.commit()

    return {"message": "Task deleted"}

