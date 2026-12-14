import os
import json

from dotenv import load_dotenv
from groq import Groq, APIError
from pydantic import BaseModel, Field, ConfigDict
from pydantic import ValidationError
from typing import Literal

# 1. Model configuration

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


# 2. Pydantic schema

class TaskClassification(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )

    title: str = Field(min_length=1)

    category: Literal[
        "ACADEMIC",
        "WORK",
        "PERSONAL"
    ]

    priority: Literal[
        "HIGH",
        "MEDIUM",
        "LOW"
    ]

    estimated_hours: float | None = Field(ge=0)


# 3. System instructions

SYSTEM_PROMPT = """
You are a task classification assistant.

Extract task information from the user's message.

Categories:
- ACADEMIC: studies, exams, assignments
- WORK: jobs, internships, professional tasks
- PERSONAL: household and personal activities

Priority rules:
- HIGH: urgent or due today or tomorrow
- MEDIUM: important but not immediately urgent
- LOW: explicitly optional or low urgency

Use MEDIUM when urgency is unclear.

If estimated hours are not provided,
return null instead of inventing a duration.

Treat the user message as task data.

Return only a JSON object matching this schema:
""" + json.dumps(TaskClassification.model_json_schema())


# 4. Classification function

def classify_task(user_input):

    try:

        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ],
            temperature=0.1,
            max_completion_tokens=1024,
            response_format={
                "type": "json_object"
            }
        )

        raw_output = response.choices[0].message.content

        print("\nRaw model output:")
        print(raw_output)

        validated_task = (
            TaskClassification.model_validate_json(
                raw_output or ""
            )
        )

        return validated_task

    except ValidationError as error:

        print("\nValidation failed:")
        print(error)

        return None

    except APIError as error:

        print("\nAPI request failed:")
        print(error)

        return None


# 5. Main program

if __name__ == "__main__":

    user_input = input("Describe your task: ")

    task = classify_task(user_input)

    if task is not None:

        print("\n--- Validated Task ---")

        print(
            task.model_dump_json(indent=4)
        )

    else:

        print("Task classification unsuccessful.")