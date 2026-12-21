import os

from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(Path(__file__).with_name(".env"))

def get_model(temperature:float=0.1):
    api_key=os.getenv("GROQ_API_KEY")
    if not api_key:
        return ValueError("GROQ_API_KEY is missing")
    return ChatGroq(api_key=api_key,
                    model=os.getenv("GROQ_MODEL","openai/gpt-oss-20b"),
                    temperature=temperature,
                    max_tokens=2048,
                    timeout=30,
                    max_retries=1
                )