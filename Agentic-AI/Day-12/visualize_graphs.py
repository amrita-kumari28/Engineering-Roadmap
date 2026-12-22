from pathlib import Path

from graph_demo import graph as linear_graph

from conditional_graph import graph as conditional_graph

from loop_graph import graph as cyclic_graph


graphs = {
    "linear": linear_graph,
    "conditional": conditional_graph,
    "cyclic": cyclic_graph
}


output_dir = Path(__file__).parent / "diagrams"

output_dir.mkdir(exist_ok=True)


for name, graph in graphs.items():

    mermaid_code = graph.get_graph().draw_mermaid()

    content = (
        f"# {name.title()} Workflow\n\n"
        f"```mermaid\n"
        f"{mermaid_code}\n"
        f"```\n"
    )

    file_path = output_dir / f"{name}_graph.md"

    file_path.write_text(
        content,
        encoding="utf-8"
    )

    print(f"Saved: {file_path.name}")