from typing import TypedDict,Literal,Annotated
from operator import add

class TaskState(TypedDict):
    task_id:int
    title:str
    estimated_hours:float
    priority:Literal["HIGH","MEDIUM","LOW","UNKNOWN"]
    recommendation:str
    logs:Annotated[list[str],add]

initial_state: TaskState={
    "task_id":3,
    "title":"",
    "estimated_hours":0.0,
    "priority":"UNKNOWN",
    "recommendation":"",
    "logs":[]
}

print(initial_state)