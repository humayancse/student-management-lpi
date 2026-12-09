
from sqlalchemy import Column, Integer, String
from database import Base

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    student_roll = Column(String(100))
    english_score = Column(Integer)
    math_score = Column(Integer)
    
  