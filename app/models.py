

from sqlalchemy import Column, Integer, String, Float, Date

from app.database import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    first_name = Column(String(100), nullable=False)

    last_name = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, nullable=False, index=True)

    department = Column(String(100), nullable=False)

    salary = Column(Float, nullable=False)

    joining_date = Column(Date, nullable=False)

