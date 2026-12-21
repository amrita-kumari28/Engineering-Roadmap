from model_config import get_model

from langchain_core.messages import(SystemMessage, HumanMessage)

model=get_model()

messages=[
    SystemMessage(
        content="You are a concise technical tutor."
    ),
    HumanMessage(
        content="Explain LangChain in three sentences."
    )
]

response=model.invoke(messages)

print("\nMODEL RESPONSE:")
print(response.content)

print("\nMESSAGE TYPE:")
print(type(response).__name__)

print("\nTOOL CALLS:")
print(response.tool_calls)

print("\nTOKEN USAGE:")
print(response.usage_metadata)