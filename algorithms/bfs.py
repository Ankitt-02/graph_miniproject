from collections import deque


def bfs_traversal(graph, start_node):
    """
    Perform Breadth-First Search traversal on the graph.

    Args:
        graph: NetworkX graph object
        start_node: The starting node for traversal

    Returns:
        list: Ordered list of visited nodes
    """
    if start_node not in graph:
        raise ValueError(f"Start node '{start_node}' not found in the graph.")

    visited = set()
    queue = deque([start_node])
    traversal_order = []

    visited.add(start_node)

    while queue:
        node = queue.popleft()
        traversal_order.append(node)

        neighbors = sorted(graph.neighbors(node))
        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return traversal_order
