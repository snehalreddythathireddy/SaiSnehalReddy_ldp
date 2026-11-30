from fastapi import FastAPI
from schemas import StudentCreate, StudentUpdate, StudentResponse

app = FastAPI()


# POST - Create Student
@app.post("/students", response_model=StudentResponse)
def create_student(student: StudentCreate):

    return {
        "id": 101,
        "name": student.name,
        "age": student.age,
        "email": student.email
    }


# PATCH - Update Student
@app.patch("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdate):

    updated_data = student.model_dump(exclude_unset=True)

    return {
        "student_id": student_id,
        "updated_details": updated_data
    }