from tool_registry import execute_tool, get_tool_definitions
import json


def display(result):
    print(json.dumps(result, indent=4))


print("\nTEST 1: Tool definitions")
display(get_tool_definitions())

print("\nTEST 2: Valid calculator")
display(execute_tool(
    "calculator",
    '{"operation":"multiply","a":12,"b":5}'
))

print("\nTEST 3: Valid task lookup")
display(execute_tool(
    "get_task",
    '{"task_id":2}'
))

print("\nTEST 4: Negative task ID")
display(execute_tool(
    "get_task",
    '{"task_id":-1}'
))

print("\nTEST 5: Unknown tool")
display(execute_tool(
    "unknown_tool",
    '{}'
))

print("\nTEST 6: Invalid JSON")
display(execute_tool(
    "get_task",
    '{"task_id":'
))

print("\nTEST 7: Unexpected arguments")
display(execute_tool(
    "get_date",
    '{"admin":true}'
))

print("\nTEST 8: Missing arguments")
display(execute_tool(
    "calculator",
    '{"operation":"add","a":5}'
))