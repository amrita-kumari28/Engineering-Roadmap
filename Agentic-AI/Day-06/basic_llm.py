import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

response = client.chat.completions.create(
    model=os.getenv("GROQ_MODEL"),
    messages=[
        {
            "role": "system",
            "content": "You are a helpful technical assistant."
        },
        {
            "role": "user",
            "content": "Explain Agentic AI in three sentences."
        }
    ],
    temperature=0.2,
    max_completion_tokens=1024
)

print(response.choices[0].message.content)

print("\n--- Model Information ---")

print("Model:", response.model)
print("Input tokens:", response.usage.prompt_tokens)
print("Output tokens:", response.usage.completion_tokens)
print("Total tokens:", response.usage.total_tokens)
print("Finish reason:", response.choices[0].finish_reason)