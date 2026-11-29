
from pydantic import BaseModel, ConfigDict


class EmployeeCreate(BaseModel):
    name: str
    age: int
    email: str
    department: str
    salary: float


class EmployeeUpdate(BaseModel):
    name: str | None = None
    age: int | None = None
    email: str | None = None
    department: str | None = None
    salary: float | None = None


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    age: int
    email: str
    department: str
    salary: float
