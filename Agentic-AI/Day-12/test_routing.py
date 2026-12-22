from conditional_graph import graph

from state_demo import initial_state

from routing_nodes import route_task

from nodes_demo import classify_task


# Test complete workflow

result = graph.invoke({
    **initial_state,
    "task_id": 3
})

assert result["priority"] == "HIGH"

assert result["recommendation"] == (
    "Prioritize this task today."
)

print("PASS: Complete workflow")


# Test all routing branches

test_cases = [
    (2.5, "HIGH", "urgent"),
    (1.5, "MEDIUM", "normal"),
    (0.5, "LOW", "later")
]


for hours, expected_priority, expected_route in test_cases:

    state = {
        **initial_state,
        "estimated_hours": hours
    }

    update = classify_task(state)

    state.update(update)

    route = route_task(state)

    assert state["priority"] == expected_priority

    assert route == expected_route

    print(
        f"PASS: {hours} hours -> "
        f"{expected_priority} -> {route}"
    )


# Test invalid priority

try:

    route_task(initial_state)

except ValueError:

    print("PASS: Unknown priority rejected")

else:

    raise AssertionError(
        "Unknown priority should be rejected"
    )


print("\nAll 5 tests passed.")