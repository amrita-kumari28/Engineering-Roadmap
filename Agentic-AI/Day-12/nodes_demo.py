from state_demo import TaskState
from task_data import TASKS

def retrieve_task(state: TaskState):
    print("Executing retrieve_task node")

    task_id=state["task_id"]
    for task in TASKS:
        if task["id"]==task_id:
            return{
                "title":task["title"],
                "estimated_hours":task["estimated_hours"],
                "logs":[f"Task {task_id} retrieved"]
            }
    raise ValueError(f"Task {task_id} retrieved")
    
def classify_task(state:TaskState):
    print("Executing classify_task node")

    hours=state["estimated_hours"]
    if hours>=2:
        priority="HIGH"
    elif hours>=1:
        priority="MEDIUM"
    else:
        priority="LOW"

    return{
        "priority":priority,
        "logs":["Priority calculated"]
    }

if __name__ == "__main__":

    state: TaskState = {
        "task_id": 3,
        "title": "",
        "estimated_hours": 0.0,
        "priority": "UNKNOWN",
        "logs": []
    }

    print("\nInitial state:")
    print(state)

    # Execute first node
    update = retrieve_task(state)

    state.update(update)

    print("\nAfter retrieve_task:")
    print(state)

    # Execute second node
    update = classify_task(state)

    state.update(update)

    print("\nAfter classify_task:")
    print(state)