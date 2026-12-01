from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


# Common employee fields
class EmployeeBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    department: str
    salary: float
    joining_date: date


# Schema for creating an employee
class EmployeeCreate(EmployeeBase):
    pass


# Schema for updating an employee
class EmployeeUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    salary: Optional[float] = None
    joining_date: Optional[date] = None


# Schema for returning employee details
class EmployeeResponse(EmployeeBase):
    id: int

    model_config = ConfigDict(from_attributes=True)



