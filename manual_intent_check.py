
from app.agent.intent import identify_intent


test_prompts = [
    "Add employee Sameer Shaik, email sameer@example.com, department IT, salary 85000, joining date 2026-12-03",
    "Show all employees",
    "Find employee with ID 5",
    "Update employee with ID 5 salary to 90000",
    "Delete employee with ID 8",
    "Hello, how are you?"
]


for prompt in test_prompts:

    result = identify_intent(prompt)

    print("\nUser Prompt:", prompt)
    print("Agent Intent:", result)
