
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas, crud

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# 1. CREATE EMPLOYEE
@router.post(
    "/",
    response_model=schemas.EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    try:
        return crud.create_employee(db, employee)

    except crud.DuplicateEmailError as e:
        raise HTTPException(status_code=400, detail=str(e))


# 2. GET EMPLOYEE BY ID
@router.get(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    try:
        return crud.get_employee(db, employee_id)

    except crud.EmployeeNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


# 3. UPDATE EMPLOYEE
@router.put(
    "/{employee_id}",
    response_model=schemas.EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee_data: schemas.EmployeeUpdate,
    db: Session = Depends(get_db)
):
    try:
        return crud.update_employee(
            db, employee_id, employee_data
        )

    except crud.EmployeeNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

    except crud.DuplicateEmailError as e:
        raise HTTPException(status_code=400, detail=str(e))


# 4. DELETE EMPLOYEE
@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):
    try:
        return crud.delete_employee(db, employee_id)

    except crud.EmployeeNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


# 5. GET ALL EMPLOYEES
@router.get(
    "/",
    response_model=list[schemas.EmployeeResponse]
)
def get_all_employees(db: Session = Depends(get_db)):
    return crud.get_all_employees(db)
