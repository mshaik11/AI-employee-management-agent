
import pytest

from app.agent.intent import extract_employee_data


def test_create_employee_with_hire_prompt():

    prompt = (
        "Hire Michael Johnson as a Cybersecurity employee "
        "with email michael.johnson@example.com, "
        "annual salary 95000, and joining date 2026-12-15"
    )

    result = extract_employee_data(prompt)

    assert result["first_name"] == "Michael"
    assert result["last_name"] == "Johnson"
    assert result["email"] == "michael.johnson@example.com"
    assert result["department"] == "Cybersecurity"
    assert result["salary"] == 95000.0
    assert result["joining_date"] == "2026-12-15"


def test_create_employee_with_named_prompt():

    prompt = (
        "Create an employee named John Smith, "
        "email john.smith@example.com, "
        "department IT, salary 80000, "
        "joining date 2026-01-15"
    )

    result = extract_employee_data(prompt)

    assert result["first_name"] == "John"
    assert result["last_name"] == "Smith"
    assert result["email"] == "john.smith@example.com"
    assert result["department"] == "IT"
    assert result["salary"] == 80000.0
    assert result["joining_date"] == "2026-01-15"


def test_create_employee_with_add_prompt():

    prompt = (
        "Add David Wilson as a Finance employee "
        "with email david.wilson@example.com "
        "and salary 90000"
    )

    result = extract_employee_data(prompt)

    assert result["first_name"] == "David"
    assert result["last_name"] == "Wilson"
    assert result["email"] == "david.wilson@example.com"
    assert result["department"] == "Finance"
    assert result["salary"] == 90000.0


def test_email_is_preserved_exactly():

    prompt = (
        "Hire Sarah Brown as an HR employee "
        "with email sarah.brown@company.org"
    )

    result = extract_employee_data(prompt)

    assert result["email"] == "sarah.brown@company.org"


def test_missing_fields_are_not_invented():

    prompt = "Hire Alex Morgan"

    result = extract_employee_data(prompt)

    assert result["first_name"] == "Alex"
    assert result["last_name"] == "Morgan"
    assert "email" not in result
    assert "department" not in result
    assert "salary" not in result
