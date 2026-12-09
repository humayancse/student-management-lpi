from database import sessionlocal 
from model.student import Student

class StudentRepository:
    
    def __init__(self):
        self.connection = sessionlocal()

    
    def create_student(self, student: Student):
        
        self.connection.add(student)
        self.connection .flush()
        self.connection.refresh(student)
        self.connection .commit()
        return student

    def get_all_studentss(self):
        students = self.connection.query(Student).all()
        return students