from tools import calculator,get_task

from pydantic import ValidationError

#test1:addition
result=calculator.invoke({
    "operation":"add",
    "a": 10,
    "b": 20
})
assert result["success"] is True
assert result["data"]["result"]==30
print("PASS:Addition")

# Test 2: Multiplication

result = calculator.invoke({
    "operation": "multiply",
    "a": 25,
    "b": 12
})

assert result["data"]["result"] == 300

print("PASS: Multiplication")


# Test 3: Division by zero

result = calculator.invoke({
    "operation": "divide",
    "a": 10,
    "b": 0
})

assert result["success"] is False
assert result["error"]["code"] == "DIVISION_BY_ZERO"

print("PASS: Division by zero")


# Test 4: Existing task

result = get_task.invoke({
    "task_id": 3
})

assert result["success"] is True
assert result["data"]["id"] == 3

print("PASS: Existing task")


# Test 5: Missing task

result = get_task.invoke({
    "task_id": 999
})

assert result["success"] is False
assert result["error"]["code"] == "TASK_NOT_FOUND"

print("PASS: Missing task")


# Test 6: Negative ID

try:

    get_task.invoke({"task_id": -1})

except ValidationError:

    print("PASS: Negative ID rejected")

else:

    raise AssertionError("Validation should fail")


# Test 7: Incorrect type

try:

    get_task.invoke({"task_id": "3"})

except ValidationError:

    print("PASS: Incorrect type rejected")

else:

    raise AssertionError("Validation should fail")


# Test 8: Unexpected argument

try:

    get_task.invoke({
        "task_id": 3,
        "admin": True
    })

except ValidationError:

    print("PASS: Unexpected argument rejected")

else:

    raise AssertionError("Validation should fail")


# Test 9: Invalid operation

try:

    calculator.invoke({
        "operation": "power",
        "a": 2,
        "b": 3
    })

except ValidationError:

    print("PASS: Invalid operation rejected")

else:

    raise AssertionError("Validation should fail")


print("\nAll 9 tests passed successfully.")