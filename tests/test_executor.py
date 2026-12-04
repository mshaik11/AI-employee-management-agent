
from datetime import date
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.agent import executor


@pytest.fixture
def mock_db(monkeypatch):
    """Provide a mocked database session."""
    db = MagicMock()
    monkeypatch.setattr(executor, "SessionLocal", lambda: db)
    return db


@pytest.fixture
def employee():
    """Provide a sample employee response."""
    return SimpleNamespace(
        id=5,
        first_name="John",
        last_name="Smith",
        email="john.smith@example.com",
        department="IT",
        salary=80000.0,
        joining_date=date(2024, 1, 15)
    )


# 1. UNKNOWN REQUEST
def test_unknown_request():
    result = executor.execute_prompt("Hello there")

    assert result["success"] is False
    assert "operation" not in result
    assert "could not identify" in result["message"].lower()


# 2. CREATE DRY RUN
def test_create_dry_run(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(
        executor, "SessionLocal", session_mock
    )

    prompt = (
        "Create employee named John Smith, "
        "email is john.smith@example.com, "
        "department is IT, salary is 80000, "
        "joining date is 2024-01-15"
    )

    result = executor.execute_prompt(prompt)

    assert result["success"] is True
    assert result["dry_run"] is True
    assert result["operation"] == "CREATE"
    session_mock.assert_not_called()


# 3. UPDATE DRY RUN
def test_update_dry_run(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(
        executor, "SessionLocal", session_mock
    )

    result = executor.execute_prompt(
        "Update employee ID 5 department to Cybersecurity "
        "and salary to 90000"
    )

    assert result["success"] is True
    assert result["dry_run"] is True
    assert result["operation"] == "UPDATE"
    assert result["employee_id"] == 5
    assert result["data"]["department"] == "Cybersecurity"
    assert result["data"]["salary"] == 90000.0

    session_mock.assert_not_called()


# 4. DELETE DRY RUN
def test_delete_dry_run(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(
        executor, "SessionLocal", session_mock
    )

    result = executor.execute_prompt("Delete employee ID 5")

    assert result["success"] is True
    assert result["dry_run"] is True
    assert result["operation"] == "DELETE"
    assert result["employee_id"] == 5

    session_mock.assert_not_called()


# 5. INVALID CREATE
def test_invalid_create_does_not_open_database(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(
        executor, "SessionLocal", session_mock
    )

    result = executor.execute_prompt(
        "Create employee named John"
    )

    assert result["success"] is False
    assert "errors" in result
    session_mock.assert_not_called()


# 6. READ ALL
def test_read_all(mock_db, monkeypatch, employee):
    monkeypatch.setattr(
        executor.crud,
        "get_all_employees",
        lambda db: [employee]
    )

    result = executor.execute_prompt("Show all employees")

    assert result["success"] is True
    assert result["operation"] == "READ_ALL"
    assert len(result["employees"]) == 1
    assert result["employees"][0]["first_name"] == "John"

    mock_db.close.assert_called_once()


# 7. READ ONE
def test_read_one(mock_db, monkeypatch, employee):
    monkeypatch.setattr(
        executor.crud,
        "get_employee",
        lambda db, employee_id: employee
    )

    result = executor.execute_prompt("Show employee ID 5")

    assert result["success"] is True
    assert result["operation"] == "READ_ONE"
    assert result["employee"]["id"] == 5

    mock_db.close.assert_called_once()


# 8. CREATE WITH WRITES ENABLED
def test_create_with_writes_enabled(
    mock_db, monkeypatch, employee
):
    create_mock = MagicMock(return_value=employee)

    monkeypatch.setattr(
        executor.crud, "create_employee", create_mock
    )

    prompt = (
        "Create employee named John Smith, "
        "email is john.smith@example.com, "
        "department is IT, salary is 80000, "
        "joining date is 2024-01-15"
    )

    result = executor.execute_prompt(
        prompt, allow_writes=True
    )

    assert result["success"] is True
    assert result["operation"] == "CREATE"
    assert result["employee"]["id"] == 5

    create_mock.assert_called_once()
    mock_db.close.assert_called_once()


# 9. UPDATE WITH WRITES ENABLED
def test_update_with_writes_enabled(
    mock_db, monkeypatch, employee
):
    update_mock = MagicMock(return_value=employee)

    monkeypatch.setattr(
        executor.crud, "update_employee", update_mock
    )

    result = executor.execute_prompt(
        "Update employee ID 5 department to Cybersecurity",
        allow_writes=True
    )

    assert result["success"] is True
    assert result["operation"] == "UPDATE"
    assert result["employee"]["id"] == 5

    update_mock.assert_called_once()
    mock_db.close.assert_called_once()


# 
# 10. DELETE WITH WRITES AND CONFIRMATION ENABLED
def test_delete_with_writes_enabled(mock_db, monkeypatch):
    delete_mock = MagicMock(return_value={
        "message": "Employee deleted successfully",
        "employee_id": 5
    })

    monkeypatch.setattr(
        executor.crud, "delete_employee", delete_mock
    )

    result = executor.execute_prompt(
        "Delete employee ID 5",
        allow_writes=True,
        confirm_delete=True
    )

    assert result["success"] is True
    assert result["operation"] == "DELETE"
    assert result["result"]["employee_id"] == 5

    delete_mock.assert_called_once()
    mock_db.close.assert_called_once()

# 11. EMPTY UPDATE MUST BE REJECTED
def test_empty_update_is_rejected(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(executor, "SessionLocal", session_mock)

    monkeypatch.setattr(
        executor,
        "identify_intent",
        lambda prompt: {
            "operation": "UPDATE",
            "employee_id": 5,
            "data": {}
        }
    )

    result = executor.execute_prompt(
        "Update employee ID 5",
        allow_writes=True
    )

    assert result["success"] is False
    assert "errors" in result
    session_mock.assert_not_called()


# 12. NULL UPDATE VALUES MUST BE REJECTED
def test_null_update_is_rejected(monkeypatch):
    session_mock = MagicMock()
    monkeypatch.setattr(executor, "SessionLocal", session_mock)

    monkeypatch.setattr(
        executor,
        "identify_intent",
        lambda prompt: {
            "operation": "UPDATE",
            "employee_id": 5,
            "data": {"salary": None}
        }
    )

    result = executor.execute_prompt(
        "Update employee ID 5",
        allow_writes=True
    )

    assert result["success"] is False
    assert "errors" in result
    session_mock.assert_not_called()


# 13. UPDATE WITHOUT EMPLOYEE ID
def test_update_without_employee_id(monkeypatch):
    db = MagicMock()
    session_mock = MagicMock(return_value=db)

    monkeypatch.setattr(executor, "SessionLocal", session_mock)

    monkeypatch.setattr(
        executor,
        "identify_intent",
        lambda prompt: {
            "operation": "UPDATE",
            "employee_id": None,
            "data": {"salary": 90000}
        }
    )

    update_mock = MagicMock()
    monkeypatch.setattr(
        executor.crud, "update_employee", update_mock
    )

    result = executor.execute_prompt(
        "Update employee salary",
        allow_writes=True
    )

    assert result["success"] is False
    assert result["message"] == "Employee ID is required."
    update_mock.assert_not_called()
    db.close.assert_called_once()


# 14. DELETE WITHOUT EMPLOYEE ID
def test_delete_without_employee_id(monkeypatch):
    db = MagicMock()
    session_mock = MagicMock(return_value=db)

    monkeypatch.setattr(executor, "SessionLocal", session_mock)

    monkeypatch.setattr(
        executor,
        "identify_intent",
        lambda prompt: {
            "operation": "DELETE",
            "employee_id": None,
            "data": {}
        }
    )

    delete_mock = MagicMock()
    monkeypatch.setattr(
        executor.crud, "delete_employee", delete_mock
    )

    result = executor.execute_prompt(
        "Delete employee",
        allow_writes=True
    )

    assert result["success"] is False
    assert result["message"] == "Employee ID is required."
    delete_mock.assert_not_called()
    db.close.assert_called_once()


# 15. DATABASE ERROR MUST TRIGGER ROLLBACK
def test_database_error_triggers_rollback(
    mock_db, monkeypatch
):
    def raise_database_error(db, employee_data):
        raise RuntimeError("Database connection failed")

    monkeypatch.setattr(
        executor.crud,
        "create_employee",
        raise_database_error
    )

    prompt = (
        "Create employee named John Smith, "
        "email john.smith@example.com, "
        "department IT, salary 80000, "
        "joining date 2024-01-15"
    )

    result = executor.execute_prompt(
        prompt,
        allow_writes=True
    )

    assert result["success"] is False
    assert result["message"] == "An unexpected error occurred."

    mock_db.rollback.assert_called_once()
    mock_db.close.assert_called_once()


# 16. DELETE REQUIRES EXPLICIT CONFIRMATION
def test_delete_requires_confirmation(mock_db, monkeypatch):
    delete_mock = MagicMock()

    monkeypatch.setattr(
        executor.crud, "delete_employee", delete_mock
    )

    result = executor.execute_prompt(
        "Delete employee ID 5",
        allow_writes=True,
        confirm_delete=False
    )

    assert result["success"] is False
    assert result["operation"] == "DELETE"
    assert "confirmation" in result["message"].lower()

    delete_mock.assert_not_called()
    mock_db.close.assert_not_called()


# 17. DELETE DRY RUN DOES NOT REQUIRE CONFIRMATION
def test_delete_dry_run_without_confirmation(monkeypatch):
    session_mock = MagicMock()

    monkeypatch.setattr(
        executor, "SessionLocal", session_mock
    )

    result = executor.execute_prompt(
        "Delete employee ID 5",
        allow_writes=False,
        confirm_delete=False
    )

    assert result["success"] is True
    assert result["dry_run"] is True
    assert result["operation"] == "DELETE"

    session_mock.assert_not_called()

