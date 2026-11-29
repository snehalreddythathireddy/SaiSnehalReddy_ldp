
from database import engine, Base
from models import Employee

Base.metadata.create_all(bind=engine)

print("Employee table created successfully!")
