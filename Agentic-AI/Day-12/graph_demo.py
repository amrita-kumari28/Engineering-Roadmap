from langgraph.graph import StateGraph, START, END
from state_demo import TaskState,initial_state
from nodes_demo import retrieve_task,classify_task

#create graph builder
builder=StateGraph(TaskState)

#register nodes
builder.add_node("retrieve",retrieve_task)
builder.add_node("classify",classify_task)

#define edges
builder.add_edge(START,"retrieve")
builder.add_edge("retrieve","classify")
builder.add_edge("classify",END)

#compile graph
graph=builder.compile()

#execute graph
if __name__=="__main__":
    print("\n Initial State:")
    print(initial_state)
    result=graph.invoke(initial_state)
    print("\n Initial State:")
    print(result)
