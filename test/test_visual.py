import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from graph import graph

from graph import graph

print("Graph object created")

print(type(graph))

print("\nMermaid Diagram:\n")

print(graph.get_graph().draw_mermaid())