from loop_state import AgentState
from tools import get_task,calculator

MAX_ITERATIONS=5

def decide_action(state:AgentState):
    print("Deciding next action...")
    completed=state["completed_steps"]
    if state["error"]:
        action="stop"
    elif state["iterations"]>=MAX_ITERATIONS:
        action="stop"
    elif "retrieve" not in completed:
        action="retrieve"
    elif "calculate" not in completed:
        action="calculate"
    elif "recommend" not in completed:
        action="recommend"
    else:
        action="stop"
    return{
        "action":action,
        "logs":[f"Decision:{action}"]
    }

def execute_tool(state: AgentState):

    action = state["action"]

    iterations = state["iterations"] + 1

    print(f"Executing action: {action}")

    if action == "retrieve":

        result = get_task(
            state["task_id"]
        )

        if not result["success"]:

            return {
                "error": "Task retrieval failed",
                "iterations": iterations,
                "logs": ["Retrieval failed"]
            }

        task = result["data"]

        return {
            "title": task["title"],

            "priority": task["priority"],

            "estimated_hours":
                task["estimated_hours"],

            "completed_steps": ["retrieve"],

            "iterations": iterations,

            "logs": ["Task retrieved"]
        }

    elif action == "calculate":

        result = calculator(
            operation="multiply",
            a=state["estimated_hours"],
            b=60
        )

        if not result["success"]:

            return {
                "error": "Calculation failed",
                "iterations": iterations,
                "logs": ["Calculation failed"]
            }

        return {
            "estimated_minutes":
                result["data"]["result"],

            "completed_steps": ["calculate"],

            "iterations": iterations,

            "logs": ["Duration calculated"]
        }

    elif action == "recommend":

        priority = state["priority"]

        if priority == "HIGH":

            recommendation = "Complete this task today."

        elif priority == "MEDIUM":

            recommendation = "Schedule this task soon."

        elif priority == "LOW":

            recommendation = "Complete when time permits."

        else:

            return {
                "error": "Invalid task priority",
                "iterations": iterations,
                "logs": ["Recommendation failed"]
            }

        return {
            "recommendation": recommendation,

            "completed_steps": ["recommend"],

            "iterations": iterations,

            "logs": ["Recommendation generated"]
        }

    return {
        "error": "Unknown action",
        "iterations": iterations,
        "logs": ["Invalid action"]
    }

def route_action(state:AgentState):
    if state["action"]=="stop":
        return "stop"
    return "continue"