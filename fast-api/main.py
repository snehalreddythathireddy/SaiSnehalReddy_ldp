from fastapi import FastAPI

app = FastAPI()

# GET - Retrieve data
@app.get("/")
def home():
    return {"message": "Welcome to FastAPI"}


@app.get("/students")
def get_students():
    return {
        "students": ["Snehal", "Rahul", "Priya"]
    }


# POST - Create data
@app.post("/students")
def create_student():
    return {
        "message": "Student created successfully"
    }


# PUT - Update data
@app.put("/students/{student_id}")
def update_student(student_id: int):
    return {
        "message": f"Student {student_id} updated"
    }

 # PATCH - Partially update data
@app.patch("/students/{student_id}")
def patch_student(student_id: int):
    return {
        "message": f"Student {student_id} partially updated"
    }


# DELETE - Delete data
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return {
        "message": f"Student {student_id} deleted"
    }