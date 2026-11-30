from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# Pydantic Model
class Student(BaseModel):
    id: int
    name: str
    age: int
    email: str


# POST - Create Student
@app.post("/students")
def create_student(student: Student):

    return {
        "message": "Student created successfully",
        "student_details": student
    }