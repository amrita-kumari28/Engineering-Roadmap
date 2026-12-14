import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_response(system_prompt, user_prompt,
                      temperature=0.2):

    response = client.chat.completions.create(
        model=os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        ),
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        temperature=temperature,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content

question = "What is a REST API?"

system_prompts = {
    "Beginner Tutor":
        "You are a teacher explaining concepts "
        "to an absolute beginner. Use simple analogies.",

    "Senior Backend Engineer":
        "You are a senior Java backend engineer. "
        "Use precise technical terminology.",

    "Concise Assistant":
        "Answer in exactly one sentence.",

    "Task Management Assistant":
        "You are a task management assistant. "
        "Only answer questions related to task management. "
        "Politely decline unrelated questions."
}

for role, prompt in system_prompts.items():

    print(f"\n--- {role} ---")

    result = generate_response(prompt, question)

    print(result)

system_prompt = "You are a creative assistant."

user_prompt = (
    "Suggest three unique names for "
    "an AI-powered task management application."
)

for temp in [0.0, 0.5, 1.0]:

    print(f"\n--- Temperature: {temp} ---")

    result = generate_response(
        system_prompt,
        user_prompt,
        temperature=temp
    )

    print(result)