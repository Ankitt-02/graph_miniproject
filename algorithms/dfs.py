def dfs_traversal(graph, start_node):
    """
    Perform Depth-First Search traversal on the graph.

    Args:
        graph: NetworkX graph object
        start_node: The starting node for traversal

    Returns:
        list: Ordered list of visited nodes
    """
    if start_node not in graph:
        raise ValueError(f"Start node '{start_node}' not found in the graph.")

    visited = set()
    traversal_order = []

    def dfs_recursive(node):
        visited.add(node)
        traversal_order.append(node)

        neighbors = sorted(graph.neighbors(node))
        for neighbor in neighbors:
            if neighbor not in visited:
                dfs_recursive(neighbor)

    dfs_recursive(start_node)
    return traversal_order
