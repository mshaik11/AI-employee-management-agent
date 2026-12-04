
# AI Employee Management Agent

A natural-language employee management agent built on an existing FastAPI and MySQL application. It interprets employee requests, identifies CRUD operations, validates extracted data, and safely executes database operations.

## Project Overview

This project extends a traditional Employee Management System with a natural-language agent architecture.

Instead of manually calling CRUD endpoints, users can submit requests such as:

- Add a new employee.
- Retrieve all employees.
- Find an employee by ID.
- Update employee information.
- Delete an employee with explicit confirmation.

## Architecture

1. **Intent Detection** – Identifies CREATE, READ, UPDATE, and DELETE requests.
2. **Data Validation** – Validates employee information using Pydantic.
3. **Execution Layer** – Routes requests to existing CRUD functions.
4. **Database Layer** – Uses SQLAlchemy to interact with MySQL.
5. **Safety Controls** – Supports dry-run execution and explicit deletion confirmation.
6. **Testing** – Uses pytest to verify agent behavior and error handling.

## Technology Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Pydantic
- Pytest

## Project Structure

```text
app/
├── agent/
│   ├── intent.py
│   ├── validator.py
│   └── executor.py
├── routers/
│   ├── agent.py
│   └── employees.py
├── crud.py
├── database.py
├── models.py
├── schemas.py
└── main.py

tests/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/ai-employee-management-agent.git
cd ai-employee-management-agent
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your database connection using environment variables. Do not commit passwords or credentials.

## Running the Application

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

```bash
python -m pytest -v
```

## Safety Features

- Dry-run mode for write operations.
- Explicit confirmation before employee deletion.
- Pydantic-based data validation.
- Database rollback on errors.
- Database session cleanup.

## Testing Status

The project currently passes all 27 automated tests in the development environment.

## Future Improvements

- LLM-powered intent recognition and entity extraction.
- Improved natural-language understanding.
- Conversation memory and multi-step workflows.
- Role-based authorization.
- Audit logging and execution history.

## Author

Sameer Shaik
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
  "email": "sachin.anise@gmail.com",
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

