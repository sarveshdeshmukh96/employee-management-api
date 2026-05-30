from fastapi import APIRouter, Depends
from sqlalchemy import text

from database import engine
from schemas import Employee
from auth import verify_token

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# Get all employees
@router.get("/")
def get_employees():

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT * FROM employees")
        )

        employees = []

        for row in result:
            employees.append({
                "id": row.id,
                "name": row.name,
                "email": row.email,
                "salary": float(row.salary),
                "designation": row.designation
            })

        return employees


# Search employee by name
@router.get("/search/{name}")
def search_employee(name: str):

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT * FROM employees WHERE name LIKE :name"),
            {"name": f"%{name}%"}
        )

        employees = []

        for row in result:
            employees.append({
                "id": row.id,
                "name": row.name,
                "email": row.email,
                "salary": float(row.salary),
                "designation": row.designation
            })

        return employees


# Get employee by ID
@router.get("/{employee_id}")
def get_employee(employee_id: int):

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT * FROM employees WHERE id=:id"),
            {"id": employee_id}
        )

        row = result.first()

        if not row:
            return {"message": "Employee not found"}

        return {
            "id": row.id,
            "name": row.name,
            "email": row.email,
            "salary": float(row.salary),
            "designation": row.designation
        }


# Add employee (Protected)
@router.post("/")
def add_employee(
    employee: Employee,
    username: str = Depends(verify_token)
):

    with engine.connect() as connection:

        connection.execute(
            text("""
                INSERT INTO employees
                (name, email, salary, designation)
                VALUES
                (:name, :email, :salary, :designation)
            """),
            {
                "name": employee.name,
                "email": employee.email,
                "salary": employee.salary,
                "designation": employee.designation
            }
        )

        connection.commit()

    return {
        "message": f"Employee added successfully by {username}"
    }


# Update employee (Protected)
@router.put("/{employee_id}")
def update_employee(
    employee_id: int,
    employee: Employee,
    username: str = Depends(verify_token)
):

    with engine.connect() as connection:

        connection.execute(
            text("""
                UPDATE employees
                SET
                    name=:name,
                    email=:email,
                    salary=:salary,
                    designation=:designation
                WHERE id=:id
            """),
            {
                "id": employee_id,
                "name": employee.name,
                "email": employee.email,
                "salary": employee.salary,
                "designation": employee.designation
            }
        )

        connection.commit()

    return {
        "message": f"Employee updated successfully by {username}"
    }


# Delete employee (Protected)
@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    username: str = Depends(verify_token)
):

    with engine.connect() as connection:

        connection.execute(
            text("DELETE FROM employees WHERE id=:id"),
            {"id": employee_id}
        )

        connection.commit()

    return {
        "message": f"Employee deleted successfully by {username}"
    }