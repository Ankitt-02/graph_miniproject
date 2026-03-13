import networkx as nx


def compute_graph_metrics(graph):
    """
    Compute various analytical metrics for the graph.

    Args:
        graph: NetworkX graph object

    Returns:
        dict: A dictionary containing all computed graph metrics
    """
    metrics = {}

    metrics["num_nodes"] = graph.number_of_nodes()
    metrics["num_edges"] = graph.number_of_edges()

    metrics["density"] = nx.density(graph)

    degree_centrality = nx.degree_centrality(graph)
    metrics["degree_centrality"] = degree_centrality

    degrees = dict(graph.degree())
    metrics["average_degree"] = (
        sum(degrees.values()) / len(degrees) if degrees else 0
    )
    metrics["max_degree_node"] = max(degrees, key=degrees.get) if degrees else None
    metrics["min_degree_node"] = min(degrees, key=degrees.get) if degrees else None

    metrics["is_connected"] = nx.is_connected(graph)

    if nx.is_connected(graph):
        metrics["diameter"] = nx.diameter(graph)
        metrics["average_shortest_path_length"] = nx.average_shortest_path_length(graph)
    else:
        metrics["diameter"] = None
        metrics["average_shortest_path_length"] = None

    metrics["num_connected_components"] = nx.number_connected_components(graph)

    return metrics
