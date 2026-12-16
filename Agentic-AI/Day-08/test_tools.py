from tools import calculator, get_date, get_task
import json


def display(result):
    print(json.dumps(result, indent=4))


print("\nTEST 1: Addition")
display(calculator("add", 25, 15))

print("\nTEST 2: Multiplication")
display(calculator("multiply", 12, 5))

print("\nTEST 3: Division")
display(calculator("divide", 100, 4))

print("\nTEST 4: Division by zero")
display(calculator("divide", 100, 0))

print("\nTEST 5: Current date")
display(get_date())

print("\nTEST 6: Existing task")
display(get_task(2))

print("\nTEST 7: Nonexistent task")
display(get_task(999))

print("\nTEST 8: Unsupported operation")
display(calculator("power", 2, 3))