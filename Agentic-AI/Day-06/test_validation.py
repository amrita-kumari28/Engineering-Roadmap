from task_classifier import TaskClassification
from pydantic import ValidationError

test_cases = {

    "Valid output": '''
    {
        "title": "Study Java",
        "category": "ACADEMIC",
        "priority": "HIGH",
        "estimated_hours": 2
    }
    ''',

    "Invalid priority": '''
    {
        "title": "Study Java",
        "category": "ACADEMIC",
        "priority": "URGENT",
        "estimated_hours": 2
    }
    ''',

    "Negative hours": '''
    {
        "title": "Study Java",
        "category": "ACADEMIC",
        "priority": "HIGH",
        "estimated_hours": -2
    }
    ''',

    "Missing fields": '''
    {
        "title": "Study Java"
    }
    ''',

    "Invalid JSON": "Complete Java tomorrow",

    "Unexpected field": '''
    {
        "title": "Study Java",
        "category": "ACADEMIC",
        "priority": "HIGH",
        "estimated_hours": 2,
        "status": "PENDING"
    }
    '''
}

for name, raw_output in test_cases.items():

    print(f"\n--- {name} ---")

    try:

        result = (
            TaskClassification.model_validate_json(
                raw_output
            )
        )

        print("PASSED")
        print(result)

    except ValidationError as error:

        print("REJECTED")
        print(error)