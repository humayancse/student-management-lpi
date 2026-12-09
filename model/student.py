from sqlalchemy import Column, Integer, String
from database import Base
class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    roll = Column(Integer, nullable=False, unique=True)
    email = Column(String(100), unique=True)
    address = Column(String(200))
    department = Column(String(50))
 
    
    