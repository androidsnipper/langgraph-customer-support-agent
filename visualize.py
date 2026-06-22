from graph import graph

png_data = graph.get_graph().draw_mermaid_png()

with open("langgraph_flow.png", "wb") as f:
    f.write(png_data)

print("Graph image created successfully!")