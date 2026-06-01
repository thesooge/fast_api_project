from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import Base, engine
from . import schemas, crud
from .deps import get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="civil project")

@app.post("/projects", response_model=schemas.ProjectOut)
def create(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db, project)

@app.get("/projects", response_model=list[schemas.ProjectOut])
def list_projects(location: str | None = None, db: Session = Depends(get_db)):
    return crud.get_projects(db, location)

@app.get("/projects/{project_id}", response_model=schemas.ProjectOut)
def get(project_id: int, db: Session = Depends(get_db)):
    project = crud.get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.put("/projects/{project_id}", response_model=schemas.ProjectOut)
def update(project_id: int, data: schemas.ProjectUpdate, db: Session = Depends(get_db)):
    project = crud.update_project(db, project_id, data)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project

@app.delete("/projects/{project_id}")
def delete(project_id: int, db: Session = Depends(get_db)):
    project = crud.delete_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"message": "Deleted successfully"}