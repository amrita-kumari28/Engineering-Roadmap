from langgraph.graph import StateGraph,START,END
from state_demo import TaskState,initial_state
from nodes_demo import retrieve_task,classify_task

from routing_nodes import(route_task,urgent_handler,normal_handler,later_handler)

#create graph bilder
builder=StateGraph(TaskState)

#register nodes
builder.add_node("retrieve",retrieve_task)
builder.add_node("classify",classify_task)
builder.add_node("urgent_handler",urgent_handler)
builder.add_node("normal_handler",normal_handler)
builder.add_node("later_handler",later_handler)

#normal edges
builder.add_edge(START,"retrieve")
builder.add_edge("retrieve","classify")

#conditional edge
builder.add_conditional_edges(
    "classify",
    route_task,{
        "urgent":"urgent_handler",
        "normal":"normal_handler",
        "later":"later_handler"
    }
)

#termination edges
builder.add_edge("urgent_handler",END)
builder.add_edge("normal_handler",END)
builder.add_edge("later_handler",END)

#compile graph
graph=builder.compile()

#execute graph
if __name__=="__main__":
    result=graph.invoke(initial_state)
    print("\n Final state:")
    print(result)