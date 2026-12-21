# Question 7: Implement the Min-Max algorithm in Python to determine the optimal decision in a two-player, turn-based game with perfect information. Evaluate the given game tree using backward induction and calculate the utility value at the root node.
# Game Tree (from question paper):
#   Level 0: MAX (A) -> B, C
#   Level 1: MIN (B) -> D, E; MIN (C) -> F, G
#   Level 2: MAX (D) -> [3, 5]; MAX (E) -> [6, 2]; MAX (F) -> [7, 4]; MAX (G) -> [1, 8]
#   Level 3: Terminal utilities (3, 5, 6, 2, 7, 4, 1, 8)

game_tree = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F", "G"],
    "D": [3, 5],
    "E": [6, 2],
    "F": [7, 4],
    "G": [1, 8],
}


def minimax(node, is_max, tree, depth=0):
    indent = "  " * depth
    role = "MAX" if is_max else "MIN"
    children = tree[node]

    # Base case: children are terminal utility values (integers/floats)
    if all(isinstance(child, (int, float)) for child in children):
        best_val = max(children) if is_max else min(children)
        best_idx = children.index(best_val)
        print(f"{indent}{node} ({role}) terminal children {children} -> {best_val}")
        return best_val, [node, f"Leaf({best_val}, idx={best_idx})"]

    child_results = []
    for child in children:
        val, path = minimax(child, not is_max, tree, depth + 1)
        child_results.append((val, path))

    if is_max:
        best_val, best_path = max(child_results, key=lambda item: item[0])
    else:
        best_val, best_path = min(child_results, key=lambda item: item[0])

    values_list = [val for val, _ in child_results]
    print(f"{indent}{node} ({role}) evaluates children {values_list} -> {best_val}")
    return best_val, [node] + best_path


if __name__ == "__main__":
    print("Evaluating Game Tree using Min-Max (Backward Induction):\n")
    optimal_value, optimal_path = minimax("A", True, game_tree)
    print(f"\nOptimal utility value at root node A (MAX): {optimal_value}")
    print(f"Optimal decision at root A: choose node {optimal_path[1]}")
    print("Optimal path:", " -> ".join(optimal_path))


# ======================================================================
# Example Output:
# ======================================================================
# Evaluating Game Tree using Min-Max (Backward Induction):
#
#     D (MAX) terminal children [3, 5] -> 5
#     E (MAX) terminal children [6, 2] -> 6
#   B (MIN) evaluates children [5, 6] -> 5
#     F (MAX) terminal children [7, 4] -> 7
#     G (MAX) terminal children [1, 8] -> 8
#   C (MIN) evaluates children [7, 8] -> 7
# A (MAX) evaluates children [5, 7] -> 7
#
# Optimal utility value at root node A (MAX): 7
# Optimal decision at root A: choose node C
# Optimal path: A -> C -> F -> Leaf(7, idx=0)
