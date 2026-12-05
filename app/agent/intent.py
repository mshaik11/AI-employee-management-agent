
import re


def extract_employee_id(prompt: str):
    """Extract employee ID from a natural-language prompt."""

    match = re.search(
        r"\b(?:employee\s*(?:with\s*)?(?:id\s*)?|id\s*)(\d+)\b",
        prompt,
        re.IGNORECASE
    )

    return int(match.group(1)) if match else None

def extract_employee_email(prompt: str):
    """Extract employee email from a natural-language prompt."""

    match = re.search(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        prompt
    )

    return match.group(0) if match else None

def extract_employee_data(prompt: str):
    """Extract employee details from a CREATE prompt."""

    data = {}

    # 1. Extract employee name
    name_patterns = [
        r"\bemployee\s+(?:named|called)\s+"
        r"([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*)?)",

        r"\b(?:named|name\s*(?:is|:)?)\s+"
        r"([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*)?)",

        r"\b(?:hire|add|create|insert|register)\s+"
        r"(?:a\s+)?(?:new\s+)?(?:employee\s+)?"
        r"([A-Za-z][A-Za-z'-]*(?:\s+[A-Za-z][A-Za-z'-]*)?)"
        r"(?=\s+(?:as|with|email|department|salary|joining)\b|[,;.]|$)"
    ]

    for pattern in name_patterns:
        name_match = re.search(pattern, prompt, re.IGNORECASE)

        if name_match:
            name_parts = name_match.group(1).strip().split()

            if len(name_parts) >= 1:
                data["first_name"] = name_parts[0]

            if len(name_parts) >= 2:
                data["last_name"] = name_parts[1]

            break

    # 2. Extract email without modifying it
    email_match = re.search(
        r"\bemail\s*(?:is|:)?\s*"
        r"([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})",
        prompt,
        re.IGNORECASE
    )

    if email_match:
        data["email"] = email_match.group(1)

    # 3. Extract department
    department_patterns = [
        r"\bdepartment\s*(?:is|:)?\s*"
        r"([A-Za-z][A-Za-z &/-]*?)"
        r"(?=\s+(?:with|email|salary|joining\s+date)\b|"
        r"\s+and\s+(?:salary|email)\b|[,;.]|$)",

        r"\bas\s+(?:an?\s+)?"
        r"([A-Za-z][A-Za-z &/-]*?)\s+employee\b"
    ]

    for pattern in department_patterns:
        department_match = re.search(
            pattern, prompt, re.IGNORECASE
        )

        if department_match:
            data["department"] = department_match.group(1).strip()
            break

    # 4. Extract salary
    salary_match = re.search(
        r"\bsalary\s*(?:is|:)?\s*\$?([\d,]+(?:\.\d{1,2})?)",
        prompt,
        re.IGNORECASE
    )

    if salary_match:
        data["salary"] = float(
            salary_match.group(1).replace(",", "")
        )

    # 5. Extract joining date
    date_match = re.search(
        r"\bjoining\s+date\s*(?:is|:)?\s*(\d{4}-\d{2}-\d{2})",
        prompt,
        re.IGNORECASE
    )

    if date_match:
        data["joining_date"] = date_match.group(1)

    return data


def extract_update_data(prompt: str):
    """Extract one or multiple fields and their new values from an UPDATE prompt."""

    data = {}

    fields = {
        "first name": "first_name",
        "last name": "last_name",
        "email": "email",
        "department": "department",
        "salary": "salary",
        "joining date": "joining_date"
    }

    field_pattern = "|".join(
        re.escape(field) for field in fields
    )

    for field, column in fields.items():

        pattern = (
            rf"\b{re.escape(field)}\s+"
            rf"(?:to|as|is|=)\s*"
            rf"(.+?)"
            rf"(?=\s+(?:and\s+)?(?:{field_pattern})\s+(?:to|as|is|=)\s*|[,;]|$)"
        )

        match = re.search(pattern, prompt, re.IGNORECASE)

        if match:
            value = match.group(1).strip()

            if column == "salary":
                try:
                    value = float(
                        value.replace("$", "").replace(",", "")
                    )
                except ValueError:
                    continue

            data[column] = value

    return data

def identify_intent(user_prompt: str):
    """
    Identify CRUD operation and extract relevant information.
    """

    prompt = user_prompt.lower().strip()

    # 1. CREATE
    if re.search(
        r"\b(add|create|insert|register|hire)\b",
        prompt
    ):
        return {
            "operation": "CREATE",
            "employee_id": None,
            "data": extract_employee_data(user_prompt)
        }

    # 2. READ ALL
    if any(phrase in prompt for phrase in [
        "show all", "list all", "get all",
        "display all", "all employees"
    ]):
        return {
            "operation": "READ_ALL",
            "employee_id": None,
            "data": {}
        }

    # 3. READ ONE
    if any(word in prompt for word in [
        "show", "find", "get", "search",
        "display", "fetch", "details"
    ]):
        email = extract_employee_email(user_prompt)

        return {
            "operation": "READ_ONE",
            "employee_id": extract_employee_id(prompt),
            "data": {"email": email} if email else {}
        }


    # 4. UPDATE
    if any(word in prompt for word in [
        "update", "change", "modify", "edit"
    ]):
        email = extract_employee_email(user_prompt)

        return {
            "operation": "UPDATE",
            "employee_id": extract_employee_id(user_prompt),
            "data": {
                **extract_update_data(user_prompt),
                **({"email": email} if email else {})
            }
        }


    # 5. DELETE
    if any(word in prompt for word in [
        "delete", "remove", "terminate"
    ]):
        return {
            "operation": "DELETE",
            "employee_id": extract_employee_id(prompt),
            "data": {}
        }

    # 6. UNKNOWN
    return {
        "operation": "UNKNOWN",
        "employee_id": None,
        "data": {}
    }
