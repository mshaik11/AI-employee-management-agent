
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

*Sameer Shaik*

*Developed as a practical backend development project using Python, FastAPI, and MySQL.*

