from model_config import get_model

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

model=get_model()

prompt=ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert {subject} tutor."
        "Explain concepts at the {level} level"
        "Include one simple example."
    ),
    (
        "human",
        "Explain {topic}."
    )
])

chain=prompt| model| StrOutputParser()

inputs={
    "subject":"Java",
    "level":"beginner",
    "topic":"Dependency Injection"
}

print("\n FORMATTED MESSAGES:")
for message in prompt.format_messages(**inputs):
    message.pretty_print()

print("\nCHAIN RESPONSE:")

result=chain.invoke(inputs)

print(result)

print("\nOUTPUT TYPE:")
print(type(result).__name__)