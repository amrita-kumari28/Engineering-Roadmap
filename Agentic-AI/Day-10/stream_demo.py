from agent import build_agent

agent = build_agent()

for update in agent.stream(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Retrieve task 3 and calculate "
                    "its estimated duration in minutes."
                )
            }
        ]
    },
    config={"recursion_limit": 20},
    stream_mode="updates"
):

    for node_name, state_update in update.items():

        print("\nNODE:", node_name)

        if isinstance(state_update, dict):

            for message in state_update.get(
                "messages", []
            ):

                message.pretty_print()

        print("-" * 50)