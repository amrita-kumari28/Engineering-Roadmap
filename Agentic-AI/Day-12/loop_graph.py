from langgraph.graph import StateGraph, START,END
from langgraph.errors import GraphRecursionError
from loop_state import AgentState,initial_state

from loop_nodes import(decide_action,execute_tool,route_action)

builder=StateGraph(AgentState)

builder.add_node("decide",decide_action)
builder.add_node("execute",execute_tool)

builder.add_edge(START,"decide")

builder.add_conditional_edges("decide",route_action,{"continue":"execute","stop":END})

builder.add_edge("execute","decide")

graph=builder.compile()

if __name__=="__main__":
    try:
        result=graph.invoke(initial_state,config={"recursion_limit":20})
        print("\nFinal result:")
        for key,value in result.items():
            print(f"{key}:{value}")
    except GraphRecursionError:
        print("Graph execution limit reached")