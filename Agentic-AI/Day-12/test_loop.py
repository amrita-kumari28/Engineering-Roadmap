from loop_graph import graph

from loop_state import initial_state

from loop_nodes import decide_action


# Test 1: Successful workflow

result = graph.invoke({
    **initial_state,
    "task_id": 3
})

assert result["estimated_minutes"] == 150

assert result["iterations"] == 3

assert result["action"] == "stop"

assert result["error"] == ""

assert result["completed_steps"] == [
    "retrieve",
    "calculate",
    "recommend"
]

print("PASS: Successful workflow")


# Test 2: Invalid task ID

result = graph.invoke({
    **initial_state,
    "task_id": 999
})

assert result["error"] != ""

assert result["action"] == "stop"

assert result["iterations"] == 1

print("PASS: Invalid task handled")


# Test 3: Maximum iteration limit

result = decide_action({
    **initial_state,
    "iterations": 5
})

assert result["action"] == "stop"

print("PASS: Maximum iterations respected")


# Test 4: Existing error

result = decide_action({
    **initial_state,
    "error": "Tool execution failed"
})

assert result["action"] == "stop"

print("PASS: Stops after error")


# Test 5: Goal already achieved

result = decide_action({
    **initial_state,
    "completed_steps": [
        "retrieve",
        "calculate",
        "recommend"
    ]
})

assert result["action"] == "stop"

print("PASS: Goal completion detected")


print("\nAll 5 tests passed.")