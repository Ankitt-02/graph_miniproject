import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx


def visualize_graph(
    graph,
    traversal_order=None,
    shortest_path=None,
    title="Graph Visualization",
    highlight_start=None,
    highlight_end=None,
):
    """
    Visualize the graph with optional traversal or path highlighting.

    Args:
        graph: NetworkX graph object
        traversal_order: list of nodes in traversal order (BFS/DFS)
        shortest_path: list of nodes representing the shortest path
        title: Title of the plot
        highlight_start: Starting node to highlight
        highlight_end: Ending node to highlight

    Returns:
        matplotlib.figure.Figure: The generated figure
    """
    fig, ax = plt.subplots(figsize=(10, 7))

    try:
        pos = nx.spring_layout(graph, seed=42, k=1.5)
    except Exception:
        pos = nx.random_layout(graph)

    default_node_color = "#AED6F1"
    traversal_color = "#F9E79F"
    path_color = "#A9DFBF"
    start_color = "#2ECC71"
    end_color = "#E74C3C"

    node_colors = {}
    for node in graph.nodes():
        node_colors[node] = default_node_color

    if traversal_order:
        for node in traversal_order:
            if node in node_colors:
                node_colors[node] = traversal_color

    if shortest_path:
        for node in shortest_path:
            if node in node_colors:
                node_colors[node] = path_color

    if highlight_start and highlight_start in node_colors:
        node_colors[highlight_start] = start_color

    if highlight_end and highlight_end in node_colors:
        node_colors[highlight_end] = end_color

    color_list = [node_colors[n] for n in graph.nodes()]

    nx.draw_networkx_edges(
        graph,
        pos,
        ax=ax,
        edge_color="#BDC3C7",
        width=1.5,
        alpha=0.7,
    )

    if shortest_path and len(shortest_path) > 1:
        path_edges = list(zip(shortest_path[:-1], shortest_path[1:]))
        existing_path_edges = [
            e for e in path_edges if graph.has_edge(e[0], e[1])
        ]
        if existing_path_edges:
            nx.draw_networkx_edges(
                graph,
                pos,
                edgelist=existing_path_edges,
                ax=ax,
                edge_color="#27AE60",
                width=3.0,
                alpha=0.9,
            )

    nx.draw_networkx_nodes(
        graph,
        pos,
        ax=ax,
        node_color=color_list,
        node_size=600,
        edgecolors="#2C3E50",
        linewidths=1.5,
    )

    if traversal_order:
        node_labels = {}
        for idx, node in enumerate(traversal_order):
            node_labels[node] = f"{node}\n({idx + 1})"
        remaining = {n: str(n) for n in graph.nodes() if n not in node_labels}
        node_labels.update(remaining)
    else:
        node_labels = {n: str(n) for n in graph.nodes()}

    nx.draw_networkx_labels(
        graph,
        pos,
        labels=node_labels,
        ax=ax,
        font_size=8,
        font_color="#2C3E50",
        font_weight="bold",
    )

    ax.set_title(title, fontsize=14, fontweight="bold", pad=15)
    ax.axis("off")

    legend_patches = []
    if traversal_order:
        legend_patches.append(
            mpatches.Patch(color=traversal_color, label="Traversed nodes (ordered)")
        )
    if shortest_path:
        legend_patches.append(
            mpatches.Patch(color=path_color, label="Shortest path")
        )
    if highlight_start:
        legend_patches.append(
            mpatches.Patch(color=start_color, label=f"Start node: {highlight_start}")
        )
    if highlight_end:
        legend_patches.append(
            mpatches.Patch(color=end_color, label=f"End node: {highlight_end}")
        )
    if legend_patches:
        ax.legend(handles=legend_patches, loc="upper left", fontsize=9)

    plt.tight_layout()
    return fig
