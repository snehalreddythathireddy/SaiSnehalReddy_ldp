
from fastapi import FastAPI
from enum import Enum

app = FastAPI()

students = {
    101: {"name": "Snehal", "age": 21, "department": "CSE"},
    102: {"name": "Rahul", "age": 22, "department": "ECE"},
    103: {"name": "Priya", "age": 20, "department": "IT"}
}

@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        return {"message": "Student not found"}

    return {
        "student_id": student_id,
        "details": students[student_id]
    }




@app.get("/categories/{category_id}/books/{book_id}")
def get_book(category_id: int, book_id: int):

    return {
        "category_id": category_id,
        "book_id": book_id,
        "message": "Book fetched successfully"
    }




class OrderStatus(str, Enum):
    pending = "pending"
    shipped = "shipped"
    delivered = "delivered"


@app.get("/orders/{status}")
def get_orders(status: OrderStatus):

    return {
        "order_status": status,
        "message": "Order status fetched successfully"
    }
