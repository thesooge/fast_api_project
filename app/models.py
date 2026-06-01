from sqlalchemy import Column, Integer, String, Date, Float
from .database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    location = Column(String, index=True)
    start_date = Column(Date)
    budget = Column(Float)

    