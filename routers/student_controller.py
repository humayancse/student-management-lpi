from fastapi import APIRouter, status

from schema import StudentCreate, StudentResponse
from service.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/student")
def add_student(student_create: StudentCreate):
    service = StudentService()
    return service.add_student(student_create)

@router.get("/students/all")
def get_all_students():
    service = StudentService()
    return service.get_all_students()