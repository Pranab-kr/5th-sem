# Question: Implement Breadth-First Search (BFS) in Python to traverse a graph level by level and find the shortest path (in number of edges) from a start node to a goal node.
# Note: Added alongside Best-First Search (03_best_first_search.py) because the exam topic list mentions "Bfs".

from collections import deque

# Unweighted graph represented as an adjacency list
graph = {
    "S": ["A", "B", "C"],
    "A": ["D", "E"],
    "B": ["F", "G"],
    "C": ["G"],
    "D": [],
    "E": ["G"],
    "F": [],
    "G": [],
}


def bfs_traversal_and_path(graph, start, goal):
    if start not in graph or goal not in graph:
        print("Start or goal node is not present in the graph.")
        return [], None

    queue = deque([start])
    visited = {start}
    parent = {start: None}
    traversal_order = []

    while queue:
        current = queue.popleft()
        traversal_order.append(current)

        if current == goal:
            break

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    if goal not in parent:
        return traversal_order, None

    # Reconstruct shortest path from goal back to start
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()

    return traversal_order, path


if __name__ == "__main__":
    start_node = "S"
    goal_node = "G"

    order, path = bfs_traversal_and_path(graph, start_node, goal_node)
    print("Graph:", graph)
    print("Start Node:", start_node)
    print("Goal Node:", goal_node)
    print("BFS Traversal Order:", " -> ".join(order))

    if path is not None:
        print("Shortest Path (fewest edges):", " -> ".join(path))
        print("Number of edges:", len(path) - 1)
    else:
        print("Path does not exist!")


# ======================================================================
# Example Output:
# ======================================================================
# Graph: {'S': ['A', 'B', 'C'], 'A': ['D', 'E'], 'B': ['F', 'G'], 'C': ['G'], 'D': [], 'E': ['G'], 'F': [], 'G': []}
# Start Node: S
# Goal Node: G
# BFS Traversal Order: S -> A -> B -> C -> D -> E -> F -> G
# Shortest Path (fewest edges): S -> B -> G
# Number of edges: 2
