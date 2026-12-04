
from app.agent.intent import identify_intent
from app.agent.validator import validate_employee_data


def process_prompt(user_prompt: str):

    print("\nUser Prompt:", user_prompt)

    # Step 1: Identify intent
    intent = identify_intent(user_prompt)

    print("Extracted Intent:", intent)

    # Step 2: Validate extracted data
    operation = intent["operation"]

    if operation in ["CREATE", "UPDATE"]:

        result = validate_employee_data(
            operation,
            intent["data"]
        )

        if result["valid"]:
            print("Validation: SUCCESS")
            print("Validated Data:", result["data"])

        else:
            print("Validation: FAILED")
            print("Errors:", result["errors"])

    else:
        print("No employee data validation required.")


if __name__ == "__main__":

    process_prompt(
        "Add employee Sameer Shaik, email sameer@example.com, department IT, salary 85000, joining date 2026-12-03"
    )

    process_prompt(
        "Change employee 5's salary to 90000"
    )

    process_prompt(
        "Add employee John Doe, email invalid-email, department IT, salary 85000, joining date 2026-12-03"
    )

    process_prompt(
        "Change employee 5's salary to -500"
    )
