from typing import Literal
from state_demo import TaskState

def route_task(
        state:TaskState
)->Literal["urgent","normal","later"]:
    priority=state["priority"]
    if priority=="HIGH":
        return "urgent"
    elif priority=="MEDIUM":
        return "normal"
    elif priority=="LOW":
        return "later"
    raise ValueError("Task priority is unknown")

def urgent_handler(state:TaskState):
    print("Executing urgent handler")
    return {
        "recommendation": "Prioritize this task today.",
        "logs":["Urgent task handled"]
    }

def normal_handler(state:TaskState):
    print("Executing normal handler")
    return {
        "recommendation": "Include this task to your upcoming schedule.",
        "logs":["Normal task handled"]
    }

def later_handler(state:TaskState):
    print("Executing later handler")
    return {
        "recommendation": "Complete this task when time permits.",
        "logs":["Low priority task handled"]
    }