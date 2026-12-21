from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    ToolMessage
)

from agent import build_agent, run_agent


agent = build_agent()

question = (
    "Retrieve task 3 and convert its "
    "estimated hours into minutes "
    "using the calculator."
)

result = run_agent(agent, question)

if result is not None:

    model_calls = 0
    tool_calls = 0

    print("\n" + "=" * 50)
    print("AGENT EXECUTION HISTORY")
    print("=" * 50)

    for index, message in enumerate(
        result["messages"],
        start=1
    ):

        print(f"\nMESSAGE {index}")
        print("Type:", type(message).__name__)

        if isinstance(message, HumanMessage):

            print("User:", message.content)

        elif isinstance(message, AIMessage):

            model_calls += 1

            if message.tool_calls:

                for call in message.tool_calls:

                    tool_calls += 1

                    print("Requested tool:", call["name"])
                    print("Arguments:", call["args"])
                    print("Call ID:", call["id"])

            else:

                print("Assistant:", message.content)

            print("Token usage:", message.usage_metadata)

        elif isinstance(message, ToolMessage):

            print("Tool result:", message.content)
            print("Tool call ID:", message.tool_call_id)
            print("Status:", message.status)

        print("-" * 50)

    print("\nEXECUTION SUMMARY")

    print("AI messages:", model_calls)

    print("Requested tool calls:", tool_calls)

    print("Total messages:", len(result["messages"]))