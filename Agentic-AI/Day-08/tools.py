import math
from datetime import datetime
from task_data import TASKS

def calculator(operation,a,b):
    
    if operation=="add":
        result=a+b

    elif operation=="subtract":
        result=a-b

    elif operation=="multiply":
        result=a*b

    elif operation=="divide":
        if b==0:
            return{
                "success": False,
                "error": {
                    "code": "DIVISION_BY_ZERO",
                    "message": "Cannot divide by zero."
                }
            }
        result=a/b

    else:
        return{
            "success": False,
            "error":{
                "code":"INVALID_OPERATION",
                "message":"Unsupported operation."
            }
        }
    if not math.isfinite(result):
        return {
            "success": False,
            "error":{
                "code":"INVALID_RESULT",
                "message": "Result is not a finite number."
            }
        }

    return{
        "success": True,
        "data":{
            "operation":operation,
            "a":a,
            "b":b,
            "result":result
        }
    }

def get_date():

    now=datetime.now().astimezone()
    return{
        "success":True,
        "data":{
            "date": now.strftime("%Y-%m-%d"),
            "day":now.strftime("%A"),
            "time":now.strftime("%H:%M:%S"),
            "timezone":now.strftime("%Z"),
            "utc_offset": now.strftime("%z")
        }
    }

def get_task(task_id):
    for task in TASKS:
        if task["id"]==task_id:
            return{
                "success":True,
                "data": task.copy()
            }
    return {
        "success":False,
        "error":{
            "code":"TASK_NOT_FOUND",
            "message":f"Task {task_id} does not exist"
        }
    }

def get_task_stats(category):
    if category=="ALL":
        filtered_tasks=TASKS
    else:
        filtered_tasks=[]

        for task in TASKS:
            if task["category"]==category:
                filtered_tasks.append(task)

    total_tasks=len(filtered_tasks)
    completed_tasks=0
    incomplete_tasks=0
    high_priority_incomplete_tasks=0
    remaining_estimated_hours=0

    for task in filtered_tasks:
        if task["completed"]:
            completed_tasks+=1
        else:
            incomplete_tasks+=1
            remaining_estimated_hours+=task["estimated_hours"]
            if task["priority"]=="HIGH":
                high_priority_incomplete_tasks+=1
    if total_tasks==0:
        completion_percentage=0.0
    else:
        completion_percentage=round((completed_tasks/total_tasks)*100,2)
    return {
        "success": True,
        "data": {
            "category": category,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "incomplete_tasks": incomplete_tasks,
            "high_priority_incomplete_tasks": high_priority_incomplete_tasks,
            "completion_percentage": completion_percentage,
            "remaining_estimated_hours": remaining_estimated_hours
        }
    }