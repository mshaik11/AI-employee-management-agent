# AI Employee Management Agent

A rule-based AI Employee Management Agent that allows users to manage employee records using natural-language requests. Built with Python, FastAPI, MySQL, SQLAlchemy, Pydantic, and Docker.

The agent identifies employee management operations, extracts relevant information, validates requests, and interacts with the MySQL database through existing CRUD functions.

## Project Overview

This project extends an existing Employee Management System with a rule-based natural-language AI agent that identifies employee operations, extracts relevant information, validates requests, and executes database operations through existing CRUD functions.

Instead of manually submitting database operations, users can enter requests such as:

- Create a new employee.
- Find an employee by ID.
- Display all employees.
- Update employee information.
- Delete an employee with explicit confirmation.

## Architecture

The application follows a modular architecture:

1. **Intent Detection:** Identifies CREATE, READ_ONE, READ_ALL, UPDATE, and DELETE operations using rule-based logic and regular expressions.
2. **Data Extraction:** Extracts employee IDs, names, email addresses, departments, salaries, and joining dates.
3. **Validation:** Validates extracted employee information using Pydantic and application validation logic.
4. **Execution:** Routes validated operations to the existing CRUD functions.
5. **Database:** Uses SQLAlchemy to communicate with MySQL.
6. **Safety Controls:** Supports dry-run execution and explicit confirmation before permanent deletion.
7. **Testing:** Uses pytest to validate agent behavior and database execution logic.

## System Architecture

```mermaid
flowchart TD
    A[User Natural Language Request] --> B[FastAPI Agent Endpoint]
    B --> C[Intent Detection]
    C --> D[Data Extraction]
    D --> E[Request Validation]
    E --> F{Operation}
    F --> G[CREATE]
    F --> H[READ ONE / READ ALL]
    F --> I[UPDATE]
    F --> J[DELETE]
    G --> K[CRUD Execution Layer]
    H --> K
    I --> K
    J --> L[Deletion Confirmation Check]
    L --> K
    K --> M[SQLAlchemy]
    M --> N[(MySQL Database)]
    N --> O[JSON Response]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and agent logic |
| FastAPI | REST API development |
| MySQL 8.0 | Relational database |
| SQLAlchemy | Database interaction |
| Pydantic | Data validation |
| PyMySQL | MySQL database driver |
| Docker | Application containerization |
| Docker Compose | Multi-container orchestration |
| Pytest | Automated testing |
| Uvicorn | ASGI application server |

## Project Structure

```text
AI-employee-management-Agent/
│
├── app/
│   ├── agent/
│   │   ├── intent.py
│   │   ├── validator.py
│   │   └── executor.py
│   │
│   ├── routers/
│   │   ├── agent.py
│   │   └── employees.py
│   │
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── main.py
│
├── tests/
│   ├── test_executor.py
│   └── test_intent.py
│
├── Images/
│   ├── AI_AGENT.png
│   ├── CREATE.png
│   ├── CREATE_OUTPUT.png
│   ├── READ_ONE.png
│   ├── READ_ONE_Output.png
│   ├── READ_ALL.png
│   ├── READ_ALL_Output.png
│   ├── UPDATE.png
│   ├── UPDATE_Output.png
│   ├── DELETE.png
│   ├── DELETE_Output.png
│   └── 27_Test_cases.png
│
├── .dockerignore
├── Dockerfile
├── compose.yaml
├── requirements-dev.txt
├── README.md
└── .gitignore
```

## API Documentation

The application exposes its interactive API documentation through Swagger UI.

**Agent endpoint:**

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/agent/execute` | Process natural-language employee requests |

Swagger UI:

```text
http://localhost:8000/docs
```

### Request Schema

```json
{
  "prompt": "Natural-language employee request",
  "execute": false,
  "confirm_delete": false
}
```

| Parameter | Description |
|---|---|
| `prompt` | Natural-language employee request |
| `execute` | Enables database write execution when true |
| `confirm_delete` | Explicitly confirms permanent employee deletion |

## CRUD Operations

### 1. CREATE

Example request:

```json
{
  "prompt": "Create an employee named Alex Johnson with email alex.johnson@example.com, department Engineering, salary 95000, and joining date 2026-12-05",
  "execute": true,
  "confirm_delete": false
}
```

The agent extracts the employee information, validates the request, and inserts the record into MySQL.

### 2. READ_ONE

Example request:

```json
{
  "prompt": "Find the employee with ID 2",
  "execute": false,
  "confirm_delete": false
}
```

Returns the matching employee record when found.

### 3. READ_ALL

Example request:

```json
{
  "prompt": "Show me all employees",
  "execute": false,
  "confirm_delete": false
}
```

Returns all employee records from the database.

### 4. UPDATE

Example request:

```json
{
  "prompt": "Update employee ID 2. Change the department to Cloud Engineering and salary to 105000.",
  "execute": true,
  "confirm_delete": false
}
```

Updates the requested employee fields.

### 5. DELETE

Example request:

```json
{
  "prompt": "Delete employee with ID 2",
  "execute": true,
  "confirm_delete": true
}
```

Deletes the employee only after explicit confirmation.

## Safety Features

- Dry-run mode allows users to preview operations without modifying database records.
- Database write operations require explicit execution through the `execute` parameter.
- Employee deletion requires explicit confirmation through `confirm_delete`.
- Pydantic-based request validation ensures structured input.
- Extracted employee information is validated before execution.
- Database transaction handling and error management help maintain data integrity.

## Docker Deployment

The application uses Docker Compose to run two services:

1. FastAPI employee agent.
2. MySQL 8.0 database.

### Prerequisites

- Docker Desktop
- Git

### 1. Clone the repository

```bash
git clone https://github.com/mshaik11/AI-employee-management-agent.git

cd AI-employee-management-agent
```


### 2. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=mysql
DB_PORT=3306
DB_NAME=employee_db
DB_USER=employee_app
DB_PASSWORD=your_secure_password
```

Use your own secure password. Never commit `.env` to GitHub.

### 3. Build and start the containers

```bash
docker compose up --build -d
```

### 4. Check container status

```bash
docker compose ps
```

The MySQL container should report a healthy status, and the employee agent should be running.

### 5. Access Swagger UI

```text
http://localhost:8000/docs
```

### 6. Stop the application

```bash
docker compose down
```

The MySQL data is stored in a named Docker volume called `mysql_data`, allowing database persistence across container restarts.

Avoid `docker compose down -v` unless you intentionally want to remove the database volume.

## Running Locally

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements-dev.txt```

Configure the required database environment variables and start the application:

```bash
uvicorn app.main:app --reload
```

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

### Test Results

**27 automated test cases passed successfully.**

The tests cover agent intent detection, request validation, execution logic, and related application behavior.

![Automated Test Results](Images/27_Test_cases.png)

## Screenshots and Demonstrations

### Agent Architecture

![AI Agent](Images/AI_AGENT.png)

### CREATE Operation

![Create Request](Images/CREATE.png)

![Create Output](Images/CREATE_OUTPUT.png)

### READ_ONE Operation

![Read One Request](Images/READ_ONE.png)

![Read One Output](Images/READ_ONE_Output.png)

### READ_ALL Operation

![Read All Request](Images/READ_ALL.png)

![Read All Output](Images/READ_ALL_Output.png)

### UPDATE Operation

![Update Request](Images/UPDATE.png)

![Update Output](Images/UPDATE_Output.png)

### DELETE Operation

![Delete Request](Images/DELETE.png)

![Delete Output](Images/DELETE_Output.png)

## Verification Summary

| Feature | Result |
|---|---|
| CREATE | Passed |
| READ_ONE | Passed |
| READ_ALL | Passed |
| UPDATE | Passed |
| DELETE | Passed |
| Dry-run execution | Passed |
| Deletion confirmation | Passed |
| Docker container restart | Passed |
| MySQL data persistence | Passed |
| Automated tests | 27/27 passed |

## Future Improvements

- LLM-powered natural-language understanding.
- More flexible entity extraction.
- Multi-step conversational workflows.
- Role-based access control.
- Audit logging and execution history.
- Improved monitoring and observability.

## Author

**Sameer Shaik**

Developed as a practical backend and AI-agent engineering project using Python, FastAPI, MySQL, and Docker.

