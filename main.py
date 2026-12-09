from fastapi import FastAPI
from model.student import Student
from model.course import Course
from database import engine, Base
from routers.student_controller import router







Base.metadata.create_all(bind=engine)
app = FastAPI(title="Student Management System")

app.include_router(router)



