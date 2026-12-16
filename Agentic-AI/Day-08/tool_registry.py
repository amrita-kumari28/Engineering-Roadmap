import json

from typing import Literal
from pydantic import BaseModel,ConfigDict,Field,ValidationError
from tools import calculator, get_date, get_task, get_task_stats


class CalculatorArguments(BaseModel):
    model_config=ConfigDict(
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

    a:float
    b:float

class DateArguments(BaseModel):
    model_config=ConfigDict(
        strict=True,
        extra="forbid"
    )

class TaskLookupArguments(BaseModel):
    model_config=ConfigDict(
        strict=True,
        extra="forbid"
    )
    task_id:int=Field(ge=1)

class TaskStatsArguments(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    category: Literal[
        "ALL",
        "ACADEMIC",
        "PERSONAL"
    ]

TOOL_REGISTRY = {

    "calculator": {
        "function": calculator,
        "arguments": CalculatorArguments,
        "description": (
            "Perform addition, subtraction, "
            "multiplication or division on two numbers. "
            "Use for mathematical calculations."
        )
    },

    "get_date": {
        "function": get_date,
        "arguments": DateArguments,
        "description": (
            "Retrieve the current local date, "
            "time, weekday and timezone."
        )
    },

    "get_task": {
        "function": get_task,
        "arguments": TaskLookupArguments,
        "description": (
            "Retrieve an existing task by its unique ID. "
            "Returns its title, category, priority, "
            "estimated hours and completion status."
        )
    },
    "get_task_stats": {
    "function": get_task_stats,
    "arguments": TaskStatsArguments,
    "description": (
        "Retrieve aggregate task statistics for "
        "ALL, ACADEMIC or PERSONAL tasks. "
        "Returns total, completed, incomplete, "
        "high-priority incomplete tasks, completion "
        "percentage and remaining estimated hours. "
        "Use ALL when no category is specified."
    )
}
}

def get_tool_definitions():

    definitions = []

    for name, config in TOOL_REGISTRY.items():

        definitions.append({
            "type": "function",
            "function": {
                "name": name,
                "description": config["description"],
                "parameters": (
                    config["arguments"]
                    .model_json_schema()
                )
            }
        })

    return definitions

def execute_tool(tool_name, raw_arguments):

    if tool_name not in TOOL_REGISTRY:

        return {
            "success": False,
            "error": {
                "code": "UNKNOWN_TOOL",
                "message": f"Tool '{tool_name}' is not registered."
            }
        }

    config = TOOL_REGISTRY[tool_name]

    try:

        arguments = json.loads(raw_arguments)

        validated = config["arguments"].model_validate(
            arguments
        )

        function = config["function"]

        return function(**validated.model_dump())

    except json.JSONDecodeError:

        return {
            "success": False,
            "error": {
                "code": "INVALID_JSON",
                "message": "Tool arguments are not valid JSON."
            }
        }

    except ValidationError as error:

        return {
            "success": False,
            "error": {
                "code": "INVALID_ARGUMENTS",
                "message": str(error)
            }
        }

    except Exception:

        return {
            "success": False,
            "error": {
                "code": "TOOL_EXECUTION_ERROR",
                "message": "An unexpected tool error occurred."
            }
        }