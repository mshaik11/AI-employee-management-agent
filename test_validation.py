
from pydantic import ValidationError

from app.schemas import EmployeeCreate, EmployeeUpdate


# Test 1: Valid employee creation
def test_valid_employee():

    employee = {
        "first_name": "Sameer",
        "last_name": "Shaik",
        "email": "sameer@example.com",
        "department": "IT",
        "salary": 85000,
        "joining_date": "2026-12-03"
    }

    result = EmployeeCreate(**employee)

    print("\nTEST 1: Valid Employee")
    print(result.model_dump())


# Test 2: Invalid email
def test_invalid_email():

    employee = {
        "first_name": "Sameer",
        "last_name": "Shaik",
        "email": "invalid-email",
        "department": "IT",
        "salary": 85000,
        "joining_date": "2026-12-03"
    }

    print("\nTEST 2: Invalid Email")

    try:
        EmployeeCreate(**employee)
    except ValidationError as error:
        print(error)


# Test 3: Invalid salary
def test_invalid_salary():

    employee = {
        "first_name": "Sameer",
        "last_name": "Shaik",
        "email": "sameer@example.com",
        "department": "IT",
        "salary": -500,
        "joining_date": "2026-12-03"
    }

    print("\nTEST 3: Invalid Salary")

    try:
        EmployeeCreate(**employee)
    except ValidationError as error:
        print(error)


# Test 4: Valid employee update
def test_valid_update():

    update_data = {
        "salary": 90000
    }

    result = EmployeeUpdate(**update_data)

    print("\nTEST 4: Valid Update")
    print(result.model_dump(exclude_unset=True))


# Test 5: Empty update
def test_empty_update():

    print("\nTEST 5: Empty Update")

    try:
        EmployeeUpdate()
    except ValidationError as error:
        print(error)


if __name__ == "__main__":

    test_valid_employee()
    test_invalid_email()
    test_invalid_salary()
    test_valid_update()
    test_empty_update()
