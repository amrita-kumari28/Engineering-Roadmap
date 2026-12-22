from typing import TypedDict,Literal,Annotated
from operator import add

class AgentState(TypedDict):
    task_id:int
    title:str
    priority:str
    estimated_hours:float
    estimated_minutes:float
    recommendation:str
    action: Literal["retrieve","calculate","recommend","stop"]
    completed_steps:Annotated[list[str],add]
    iterations:int
    error:str
    logs:Annotated[list[str],add]

initial_state:AgentState={
    "task_id":3,
    "title":"",
    "priority":"UNKNOWN",
    "estimated_hours":0.0,
    "estimated_minutes":0.0,
    "recommendation":"",
    "action":"retrieve",
    "completed_steps":[],
    "iterations":0,
    "error":"",
    "logs":[]
}