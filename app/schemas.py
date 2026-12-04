
from datetime import date
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    model_validator
)


# Common employee fields
class EmployeeBase(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    first_name: str = Field(min_length=1)
    last_name: str = Field(min_length=1)
    email: EmailStr
    department: str = Field(min_length=1)
    salary: float = Field(gt=0)
    joining_date: date


# Schema for creating an employee
class EmployeeCreate(EmployeeBase):
    pass


# Schema for updating an employee
class EmployeeUpdate(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    first_name: Optional[str] = Field(default=None, min_length=1)
    last_name: Optional[str] = Field(default=None, min_length=1)
    email: Optional[EmailStr] = None
    department: Optional[str] = Field(default=None, min_length=1)
    salary: Optional[float] = Field(default=None, gt=0)
    joining_date: Optional[date] = None

    @model_validator(mode="after")
    def validate_update_fields(self):

        if not self.model_fields_set:
            raise ValueError("At least one field must be provided for update")

        if all(getattr(self, field) is None for field in self.model_fields_set):
            raise ValueError("At least one non-null update value is required")

        return self


# Schema for returning employee details
class EmployeeResponse(EmployeeBase):

    id: int

    model_config = ConfigDict(from_attributes=True)


# Schema for natural-language agent requests
class AgentRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    prompt: str = Field(
        min_length=1,
        description="Natural-language employee management request"
    )

    execute: bool = Field(
        default=False,
        description="Execute database writes when true; otherwise use dry-run"
    )

    confirm_delete: bool = Field(
        default=False,
        description="Explicitly confirm permanent employee deletion"
    )
