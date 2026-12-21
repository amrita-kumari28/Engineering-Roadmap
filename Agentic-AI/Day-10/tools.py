import math 

from typing import Literal
from pydantic import BaseModel,Field, ConfigDict
from langchain_core.tools import tool
from task_data import TASKS

#input schema 
class CalculatorInput(BaseModel):
    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False
    )
    operation:Literal[
        "add",
        "subtract",
        "multiply",
        "divide"
    ]
    a:float=Field(description="First number")
    b:float=Field(description="Second number")

class TaskLookupInput(BaseModel):
    model_config=ConfigDict(
        strict=True,
        extra="forbid"
    )
    task_id:int=Field(ge=1,description="Unique positive task Id")

#calculator tool

@tool(args_schema=CalculatorInput)
def calculator(
    operation:str,
    a:float,
    b:float
)->dict:
    """Perform addition,subtraction,multiplication or division."""

    if operation=="add":
        result=a+b
    elif operation=="subtract":
        result=a-b
    elif operation=="multiply":
        result=a*b
    elif operation=="divide":
        if b==0:
            return{
                "success":False,
                "error":{
                    "code":"DIVISION_BY_ZERO",
                    "message":"Cannot divide by zero."
                }
            }
        result=a/b
    else:
        return{
            "success":False,
            "error":{
                "code":"INVALID_OPERATION",
                "message":"Unsupported operation."
            }
        }
    if not math.isfinite(result):
        return{
            "success":False,
            "error":{
                "code":"INVALID_RESULT",
                "message":"Result is not finite."
            }
        }
    return{
        "success":True,
        "data":{
            "operation":operation,
            "a":a,
            "b":b,
            "result":result
        }
    }

#task lookup tool

@tool(args_schema=TaskLookupInput)
def get_task(task_id:int)->dict:
    """Retrieve task details using a unique positive task ID"""
    for task in TASKS:
        if task["id"]==task_id:
            return {
                "success": True,
                "data": task.copy()
            }

    return {
        "success": False,
        "error": {
            "code": "TASK_NOT_FOUND",
            "message": f"Task {task_id} does not exist."
        }
    }