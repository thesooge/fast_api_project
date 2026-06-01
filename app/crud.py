from sqlalchemy.orm import Session
from . import models, schemas

def create_project(db: Session, project: schemas.ProjectCreate):
    db_project = models.Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

def get_projects(db: Session, location: str | None = None):
    query = db.query(models.Project)
    if location:
        query = query.filter(models.Project.location == location)
    return query.all()

def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()

def update_project(db: Session, project_id: int, data: schemas.ProjectUpdate):
    project = get_project(db, project_id)
    if not project:
        return None
    for key, value in data.dict().items():
        setattr(project, key, value)
    db.commit()
    db.refresh(project)
    return project

def delete_project(db: Session, project_id: int):
    project = get_project(db, project_id)
    if not project:
        return None
    db.delete(project)
    db.commit()
    return project