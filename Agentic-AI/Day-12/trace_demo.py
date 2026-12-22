from loop_graph import graph

from loop_state import initial_state


step = 0

for update in graph.stream(
    initial_state,
    config={"recursion_limit": 20},
    stream_mode="updates"
):

    step += 1

    for node_name, changes in update.items():

        print(f"\nStep {step}")

        print(f"Node: {node_name}")

        print(f"Updates: {changes}")