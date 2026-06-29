from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import db

app = FastAPI()

db.create_table()


class Employee(BaseModel):
    name: str
    department: str
    email: str


@app.get("/employees")
def get_employees():
    return db.get_all()


@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    employee = db.get_one(emp_id)

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employee


@app.post("/employees")
def add_employee(employee: Employee):
    return db.add_employee(
        employee.name,
        employee.department,
        employee.email
    )


@app.put("/employees/{emp_id}")
def update_employee(emp_id: int, employee: Employee):

    if not db.get_one(emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")

    return db.update_employee(
        emp_id,
        employee.name,
        employee.department,
        employee.email
    )


@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):

    if not db.get_one(emp_id):
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete_employee(emp_id)

    return {"message": "Employee deleted successfully"}