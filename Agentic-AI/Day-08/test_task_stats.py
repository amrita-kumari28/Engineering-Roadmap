from tool_registry import execute_tool
import json

def display(result):
    print(json.dumps(result,indent=4))

print("\nTEST 1: All tasks")
display(execute_tool(
    "get_task_stats",
    '{"category":"ALL"}'
))

print("\nTEST 2: Academic tasks")
display(execute_tool(
    "get_task_stats",
    '{"category":"ACADEMIC"}'
))

print("\nTEST 3: Personal tasks")
display(execute_tool(
    "get_task_stats",
    '{"category":"PERSONAL"}'
))

print("\nTEST 4: Invalid category")
display(execute_tool(
    "get_task_stats",
    '{"category":"WORK"}'
))

print("\nTEST 5: Missing category")
display(execute_tool(
    "get_task_stats",
    '{}'
))

print("\nTEST 6: Invalid data type")
display(execute_tool(
    "get_task_stats",
    '{"category":123}'
))

print("\nTEST 7: Unexpected argument")
display(execute_tool(
    "get_task_stats",
    '{"category":"ALL","admin":true}'
))

print("\nTEST 8: Malformed JSON")
display(execute_tool(
    "get_task_stats",
    '{"category":'
))

print("\nTEST 9: Unknown tool")
display(execute_tool(
    "delete_all_tasks",
    '{}'
))

from unittest.mock import patch

print("\nTEST 10: Empty dataset")

with patch("tools.TASKS", []):
    result = execute_tool(
        "get_task_stats",
        '{"category":"ALL"}'
    )

    display(result)

    assert result["success"] is True
    assert result["data"]["total_tasks"] == 0
    assert result["data"]["completion_percentage"] == 0.0
    assert result["data"]["remaining_estimated_hours"] == 0