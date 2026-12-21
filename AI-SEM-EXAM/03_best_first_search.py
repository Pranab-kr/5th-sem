# Question: Implement Greedy Best-First Search (BFS) in Python using a priority queue and heuristic values to find a path from a start node to a goal node.
# Note: Matches ai-python/best_first.py; added alongside Breadth-First Search (02_breadth_first_search.py) because the exam topic list mentions "Bfs".

import heapq

graph_relation = {
    "S": ["A", "B", "C"],
    "A": ["D", "E", "G"],
    "B": ["G"],
    "C": ["G"],
    "E": [],
    "D": [],
    "G": [],
}

heuristic = {
    "S": 8,
    "A": 8,
    "B": 2,
    "C": 3,
    "D": -1,
    "E": -1,
    "G": 0,
}


def best_first_search(graph, start, goal, heuristic):
    if start not in graph or goal not in graph:
        print("Start or goal node is not present in the graph.")
        return {}, []

    # Min-heap ordered by heuristic value h(n)
    queue = [(heuristic.get(start, float("inf")), start)]
    came_from = {start: None}
    expanded_order = []

    while queue:
        h_val, current_node = heapq.heappop(queue)
        expanded_order.append(current_node)
        print(f"Expanding node: {current_node} (h={h_val})")

        if current_node == goal:
            break

        for neighbor in graph.get(current_node, []):
            if neighbor not in came_from:
                came_from[neighbor] = current_node
                heapq.heappush(queue, (heuristic.get(neighbor, float("inf")), neighbor))

    return came_from, expanded_order


def reconstruct_path(came_from, start, goal):
    if goal not in came_from:
        return None

    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path


if __name__ == "__main__":
    start_node = "S"
    goal_node = "G"

    came_from, expanded_order = best_first_search(
        graph_relation, start_node, goal_node, heuristic
    )
    path = reconstruct_path(came_from, start_node, goal_node)

    print("\nParent Map:", came_from)
    print("Expanded Order:", " -> ".join(expanded_order))

    if path is None:
        print("Path does not exist!")
    else:
        print("Best-First Search (BFS) path from start-node to goal-node:", path)
        print("Formatted Path:", " -> ".join(path))


# ======================================================================
# Example Output:
# ======================================================================
# Expanding node: S (h=8)
# Expanding node: B (h=2)
# Expanding node: G (h=0)
#
# Parent Map: {'S': None, 'A': 'S', 'B': 'S', 'C': 'S', 'G': 'B'}
# Expanded Order: S -> B -> G
# Best-First Search (BFS) path from start-node to goal-node: ['S', 'B', 'G']
# Formatted Path: S -> B -> G
