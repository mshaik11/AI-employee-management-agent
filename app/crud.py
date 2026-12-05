
from sqlalchemy.orm import Session

from app import models, schemas


# Custom exceptions
class EmployeeNotFoundError(Exception):
    pass


class DuplicateEmailError(Exception):
    pass


# 1. CREATE EMPLOYEE
def create_employee(
    db: Session,
    employee_data: schemas.EmployeeCreate
):
    # Check whether email already exists
    existing_employee = db.query(models.Employee).filter(
        models.Employee.email == employee_data.email
    ).first()

    if existing_employee:
        raise DuplicateEmailError("Employee email already exists")

    # Create employee object
    new_employee = models.Employee(
        **employee_data.model_dump()
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# 2. GET EMPLOYEE BY ID
def get_employee(
    db: Session,
    employee_id: int
):
    employee = db.query(models.Employee).filter(
        models.Employee.id == employee_id
    ).first()

    if employee is None:
        raise EmployeeNotFoundError("Employee not found")

    return employee
# 3. GET EMPLOYEE BY EMAIL

def get_employee_by_email(
    db: Session,
    email: str
):
    employee = db.query(models.Employee).filter(
        models.Employee.email == email
    ).first()

    if employee is None:
        raise EmployeeNotFoundError("Employee not found")

    return employee

# 3. GET ALL EMPLOYEES
def get_all_employees(db: Session):
    return db.query(models.Employee).all()


# 4. UPDATE EMPLOYEE
def update_employee(
    db: Session,
    employee_id: int,
    employee_data: schemas.EmployeeUpdate
):
    employee = get_employee(db, employee_id)

    update_data = employee_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    # Check for duplicate email
    if "email" in update_data:
        existing_email = db.query(models.Employee).filter(
            models.Employee.email == update_data["email"],
            models.Employee.id != employee_id
        ).first()

        if existing_email:
            raise DuplicateEmailError(
                "Email already belongs to another employee"
            )

    # Update only supplied fields
    for key, value in update_data.items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)

    return employee


# 5. DELETE EMPLOYEE
def delete_employee(
    db: Session,
    employee_id: int
):
    employee = get_employee(db, employee_id)

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully",
        "employee_id": employee_id
    }
