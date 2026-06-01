from pydantic import BaseModel
from datetime import date

class ProjectBase(BaseModel):
    title: str
    location: str
    start_date: date
    budget: float

class ProjectCreate(ProjectBase):
    pass

class ProjectUpdate(ProjectBase):
    pass

class ProjectOut(ProjectBase):
    id: int

    class Config:
        orm_mode = True