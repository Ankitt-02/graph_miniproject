import networkx as nx


def dijkstra_shortest_path(graph, source_node, target_node=None):
    """
    Compute the shortest path using Dijkstra's algorithm.

    Args:
        graph: NetworkX graph object
        source_node: Starting node
        target_node: (Optional) Target node. If None, computes paths to all nodes.

    Returns:
        dict with keys:
            - 'path': list of nodes in the shortest path (if target_node given)
            - 'length': total path length
            - 'all_paths': dict of all shortest paths from source (if no target)
            - 'all_lengths': dict of all shortest distances from source
    """
    if source_node not in graph:
        raise ValueError(f"Source node '{source_node}' not found in the graph.")

    if target_node is not None:
        if target_node not in graph:
            raise ValueError(f"Target node '{target_node}' not found in the graph.")

        try:
            path = nx.dijkstra_path(graph, source_node, target_node)
            length = nx.dijkstra_path_length(graph, source_node, target_node)
            return {
                "path": path,
                "length": length,
                "all_paths": None,
                "all_lengths": None,
            }
        except nx.NetworkXNoPath:
            return {
                "path": [],
                "length": float("inf"),
                "all_paths": None,
                "all_lengths": None,
            }
    else:
        lengths = dict(nx.single_source_dijkstra_path_length(graph, source_node))
        paths = dict(nx.single_source_dijkstra_path(graph, source_node))
        return {
            "path": None,
            "length": None,
            "all_paths": paths,
            "all_lengths": lengths,
        }
