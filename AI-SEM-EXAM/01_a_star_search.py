# Question: Implement the A* Search Algorithm in Python to find the shortest weighted path from a start node to a goal node using heuristic values f(n) = g(n) + h(n).
# Note: Also covers "Water jug and A*" (A* part).

# Heuristic values h(n)
heuristic = {
    "A": 11,
    "B": 6,
    "C": 99,
    "D": 1,
    "E": 7,
    "G": 0,
}

# Weighted undirected graph: node -> list of (neighbor, edge_cost)
graph = {
    "A": [("B", 2), ("E", 3)],
    "B": [("A", 2), ("C", 1), ("G", 9)],
    "C": [("B", 1)],
    "D": [("E", 6), ("G", 1)],
    "E": [("A", 3), ("D", 6)],
    "G": [("B", 9), ("D", 1)],
}


def get_neighbors(node):
    return graph.get(node, [])


def a_star(start_node, stop_node):
    if start_node not in graph or stop_node not in graph:
        print("Start or goal node is not present in the graph.")
        return None, float("inf")

    open_set = {start_node}
    closed_set = set()

    g = {start_node: 0}
    parent = {start_node: start_node}

    print(f"Searching path from {start_node} to {stop_node} using A* Search:\n")

    while open_set:
        # Select node in open_set with minimum f(n) = g(n) + h(n)
        n = min(open_set, key=lambda node: (g[node] + heuristic.get(node, 0), node))
        f_val = g[n] + heuristic.get(n, 0)
        print(f"Expanding node: {n} (g={g[n]}, h={heuristic.get(n, 0)}, f={f_val})")

        # Goal reached
        if n == stop_node:
            path = []
            current = n
            while parent[current] != current:
                path.append(current)
                current = parent[current]
            path.append(start_node)
            path.reverse()

            print("\nPath found:", " -> ".join(path))
            print("Path list:", path)
            print("Total path cost:", g[stop_node])
            return path, g[stop_node]

        for m, weight in get_neighbors(n):
            new_cost = g[n] + weight

            # Node discovered for the first time
            if m not in open_set and m not in closed_set:
                open_set.add(m)
                parent[m] = n
                g[m] = new_cost
            # Better path found to an already seen node
            elif new_cost < g.get(m, float("inf")):
                g[m] = new_cost
                parent[m] = n
                if m in closed_set:
                    closed_set.remove(m)
                open_set.add(m)

        open_set.remove(n)
        closed_set.add(n)

    print("\nPath does not exist!")
    return None, float("inf")


if __name__ == "__main__":
    start_node = "A"
    goal_node = "G"
    a_star(start_node, goal_node)


# ======================================================================
# Example Output:
# ======================================================================
# Searching path from A to G using A* Search:
#
# Expanding node: A (g=0, h=11, f=11)
# Expanding node: B (g=2, h=6, f=8)
# Expanding node: E (g=3, h=7, f=10)
# Expanding node: D (g=9, h=1, f=10)
# Expanding node: G (g=10, h=0, f=10)
#
# Path found: A -> E -> D -> G
# Path list: ['A', 'E', 'D', 'G']
# Total path cost: 10
