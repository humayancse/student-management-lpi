from repository.student_repository import StudentRepository
from schema import StudentCreate, StudentUpdate,StudentResponse
from model.student import Student

class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def get_student(self):
        students = self.repository.get_all_students()
        response_list = []
        for student in students:
            response_list.append(StudentResponse.model_validate(student))
        return response_list    

    
    def add_student(self, student_create: StudentCreate):
       model_student = Student(**student_create.model_dump())
       db_object = self.repository.create_student(model_student)
       return db_object

    def get_all_students(self):
        students = self.repository.get_all_studentss()
        student_list = []
        for student in students:
            student_list.append(StudentResponse.model_validate(student))
        return student_list