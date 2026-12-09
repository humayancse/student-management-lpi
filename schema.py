from typing import Optional
from pydantic import BaseModel
class StudentCreate(BaseModel):
    name: str
    roll: str
    email: str
    department: str
   


class StudentResponse(StudentCreate):
    id: int
   

    class Config:
        orm_mode = True

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None