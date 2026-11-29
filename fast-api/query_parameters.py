
from fastapi import FastAPI, Query

app = FastAPI()

students = [
    {"id": 101, "name": "Snehal", "age": 21, "department": "CSE"},
    {"id": 102, "name": "Rahul", "age": 22, "department": "ECE"},
    {"id": 103, "name": "Priya", "age": 21, "department": "CSE"},
    {"id": 104, "name": "Arjun", "age": 20, "department": "IT"}
]


products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Mobile", "price": 20000},
    {"id": 3, "name": "Laptop Stand", "price": 1500},
    {"id": 4, "name": "Keyboard", "price": 2000}
]


@app.get("/students")
def get_students(
    age: int | None = None,
    department: str | None = None
):
    result = students

    if age is not None:
        result = [s for s in result if s["age"] == age]

    if department is not None:
        result = [
            s for s in result
            if s["department"].lower() == department.lower()
        ]

    return {"students": result}



@app.get("/products/search")
def search_products(keyword: str):

    result = [
        p for p in products
        if keyword.lower() in p["name"].lower()
    ]

    return {"products": result}



@app.get("/students/pagination")
def get_students_pagination(
    page: int = 1,
    limit: int = 2
):
    start = (page - 1) * limit
    end = start + limit

    result = students[start:end]

    return {
        "page": page,
        "limit": limit,
        "students": result
    }



@app.get("/products")
def get_products(
    price: float = Query(gt=0, le=100000)
):
    return {
        "price": price,
        "message": "Valid product price"
    }
