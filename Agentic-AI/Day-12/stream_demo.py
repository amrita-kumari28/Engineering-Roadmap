# for observing what every node is doing

from graph_demo import graph
from state_demo import initial_state

for update in graph.stream(initial_state,stream_mode="values"):
    print("\n Node update:")
    print(update)