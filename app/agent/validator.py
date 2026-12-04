
from pydantic import ValidationError

from app.schemas import EmployeeCreate, EmployeeUpdate


def validate_employee_data(operation: str, data: dict):
    """
    Validate extracted employee data using Pydantic.

    CREATE -> EmployeeCreate
    UPDATE -> EmployeeUpdate
    """

    try:

        if operation == "CREATE":
            validated_data = EmployeeCreate(**data)

            return {
                "valid": True,
                "data": validated_data.model_dump()
            }

        elif operation == "UPDATE":
            validated_data = EmployeeUpdate(**data)

            return {
                "valid": True,
                "data": validated_data.model_dump(exclude_unset=True)
            }

        else:
            return {
                "valid": True,
                "data": data
            }

    except ValidationError as error:

        return {
            "valid": False,
            "errors": error.errors()
        }
