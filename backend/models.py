from sqlalchemy import Column, Integer, String, Date
from db import Base

class Case(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True)
    case_number = Column(String)
    court = Column(String)
    judge = Column(String)
    stage = Column(String)
    next_hearing = Column(Date)
