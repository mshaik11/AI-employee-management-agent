# Employee Management System

A RESTful Employee Management API built using **Python, FastAPI, and MySQL**. This project demonstrates backend development fundamentals, database integration, and CRUD operations.

## Project Overview

The Employee Management System allows users to manage employee records through REST API endpoints.

### Features

- Create a new employee
- Retrieve employee details by ID
- Update existing employee information
- Delete an employee by ID
- Retrieve all employees
- MySQL database integration
- Interactive API documentation using Swagger UI

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| FastAPI | Backend API framework |
| MySQL | Relational database |
| SQLAlchemy | ORM and database operations |
| PyMySQL | MySQL connectivity |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Swagger UI | API testing and documentation |

## Project Structure

```text
employee-management/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   │
│   └── routers/
│       ├── __init__.py
│       └── employees.py
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/mshaik11/Employee_Management_System.git
```

### 2. Navigate to the project directory

```bash
cd Employee_Management_System
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL

Create a MySQL database and configure your database connection details in a local `.env` file.

**Note:** Never upload database passwords or other sensitive credentials to GitHub.

### 6. Run the FastAPI application

```bash
uvicorn app.main:app --reload
```

## API Documentation

Once the application is running, access the interactive Swagger documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| POST | `/employees/` | Create an employee |
| GET | `/employees/` | Retrieve all employees |
| GET | `/employees/{employee_id}` | Retrieve employee by ID |
| PUT | `/employees/{employee_id}` | Update employee details |
| DELETE | `/employees/{employee_id}` | Delete employee by ID |

*These endpoint paths assume the employee router is mounted at `/employees`.*

## Sample Employee Request

```json
{
  "first_name": "Sameer",
  "last_name": "Shaik",
  "email": "sameer.shaik@gmail.com",
  "department": "IT",
  "salary": 75000,
  "joining_date": "2026-12-01"
}
```

## Sample API Response

```json
{
  "id": 1,
  "first_name": "Sachin",
  "last_name": "anise",
  "email": "sachin.anise@example.com",
  "department": "IT",
  "salary": 75000,
  "joining_date": "2026-12-01"
}
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Developing RESTful APIs using FastAPI.
- Integrating Python applications with MySQL.
- Implementing CRUD operations.
- Working with SQLAlchemy ORM.
- Validating API request and response data using Pydantic.
- Testing APIs using Swagger UI.
- Managing source code using Git and GitHub.

## Author

**Sameer Shaik**

GitHub: https://github.com/mshaik11

---

*Developed as a practical backend development project using Python, FastAPI, and MySQL.*

