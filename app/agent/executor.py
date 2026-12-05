
from app.agent.intent import identify_intent
from app.agent.validator import validate_employee_data
from app.database import SessionLocal
from app import crud, schemas


def execute_prompt(
    user_prompt: str,
    allow_writes: bool = False,
    confirm_delete: bool = False
):
    """
    Execute a natural-language employee request.

    CREATE, UPDATE, DELETE:
        Dry-run by default. Database changes require allow_writes=True.

    READ_ALL, READ_ONE:
        Execute database reads normally.
    """

    # Step 1: Identify the requested operation
    intent = identify_intent(user_prompt)

    operation = intent["operation"]
    employee_id = intent["employee_id"]
    data = intent["data"]

    # Step 2: Handle unknown requests
    if operation == "UNKNOWN":
        return {
            "success": False,
            "message": "I could not identify a valid employee operation."
        }

    # Step 3: Validate CREATE and UPDATE data
    if operation in ["CREATE", "UPDATE"]:
        validation = validate_employee_data(operation, data)

        if not validation["valid"]:
            return {
                "success": False,
                "message": "Employee data validation failed.",
                "errors": validation["errors"]
            }

        data = validation["data"]

   

    # Step 4: Protect the database from accidental writes

    if operation in ["CREATE", "UPDATE", "DELETE"] and not allow_writes:
        return {
            "success": True,
            "dry_run": True,
            "message": f"{operation} request identified and validated. No database changes were made.",
            "operation": operation,
            "employee_id": employee_id,
            "data": data
        }


    # Step 4B: Require explicit DELETE confirmation
    if operation == "DELETE" and employee_id is not None and not confirm_delete:
        return {
            "success": False,
            "message": "Employee deletion requires explicit confirmation.",
            "operation": operation,
            "employee_id": employee_id
        }

    # Step 5: Open a database session
    db = SessionLocal()

    try:
            # Validate DELETE employee ID
        if operation == "DELETE" and not employee_id:
          return {
            "success": False,
            "message": "Employee ID is required.",
            "operation": operation
        }
       

        # CREATE
        if operation == "CREATE":
            employee_data = schemas.EmployeeCreate(**data)
            result = crud.create_employee(db, employee_data)

        # READ ALL
        elif operation == "READ_ALL":
            result = crud.get_all_employees(db)

            return {
                "success": True,
                "operation": operation,
                "employees": [
                    schemas.EmployeeResponse.model_validate(employee).model_dump(mode="json")
                    for employee in result
                ]
            }

       # READ ONE
        elif operation == "READ_ONE":
            email = data.get("email")

            if employee_id is not None:
               result = crud.get_employee(db, employee_id)

            elif email:
                result = crud.get_employee_by_email(db, email)

            else:
                return {
                    "success": False,
                    "message": "Employee ID or email is required.",
                    "operation": operation
                }


        # UPDATE
        elif operation == "UPDATE":
            email = data.get("email")

            if employee_id is not None:
                target_employee = crud.get_employee(db, employee_id)

            elif email:
                target_employee = crud.get_employee_by_email(db, email)

            else:
                return {
                  "success": False,
                  "message": "Employee ID is required."
}
            resolved_employee_id = target_employee.id

            update_data = {
                key: value
                for key, value in data.items()
                if key != "email"
            }

            employee_data = schemas.EmployeeUpdate(**update_data)

            result = crud.update_employee(
                db,
                resolved_employee_id,
                employee_data
            )

        # DELETE
        elif operation == "DELETE":
            if employee_id is None:
                return {
                    "success": False,
                    "message": "Employee ID is required."
                }

            result = crud.delete_employee(db, employee_id)

            return {
                "success": True,
                "operation": operation,
                "result": result
            }

        # Step 6: Convert SQLAlchemy result into a response dictionary
        return {
            "success": True,
            "operation": operation,
            "employee": schemas.EmployeeResponse.model_validate(result).model_dump(mode="json")
        }

    except crud.EmployeeNotFoundError as error:
        db.rollback()
        return {
            "success": False,
            "message": str(error)
        }

    except crud.DuplicateEmailError as error:
        db.rollback()
        return {
            "success": False,
            "message": str(error)
        }

    except Exception as error:
        db.rollback()
        return {
            "success": False,
            "message": "An unexpected error occurred.",
            "error": str(error)
        }

    finally:
        # Always close the database session
        db.close()
