# Question 8: Develop a Python program that applies Alpha-Beta Pruning to the Min-Max game-tree evaluation process. Implement the MAX and MIN operations, eliminate unnecessary branches wherever possible, and display the final optimal Minimax value from MAX's perspective.
# Game Tree (Q8): A(MAX)->B,C(MIN)->D,E,F,G(MAX)->[4, 7, 2, 6, 8, 5, 9, 3]

import math

NODE_NAMES = [["A"], ["B", "C"], ["D", "E", "F", "G"]]


def alpha_beta(depth, idx, is_max, values, alpha, beta, target_depth, pruned):
    if depth == target_depth:
        return values[idx], [str(values[idx])]

    name = NODE_NAMES[depth][idx]
    best, best_path = (-math.inf if is_max else math.inf), []

    for i in range(2):
        val, path = alpha_beta(depth + 1, idx * 2 + i, not is_max, values, alpha, beta, target_depth, pruned)
        if (is_max and val > best) or (not is_max and val < best):
            best, best_path = val, path
        if is_max:
            alpha = max(alpha, val)
        else:
            beta = min(beta, val)

        if beta <= alpha and i == 0:
            skipped = values[idx * 2 + 1] if depth + 1 == target_depth else f"subtree {NODE_NAMES[depth + 1][idx * 2 + 1]}"
            pruned.append(f"{name}: leaf {skipped} (alpha={alpha} >= beta={beta})" if depth + 1 == target_depth else f"{name}: {skipped} (alpha={alpha} >= beta={beta})")
            print(f"Pruned {skipped} under {name} (alpha={alpha}, beta={beta})")
            break

    print(f"{name} ({'MAX' if is_max else 'MIN'}) -> {best}")
    return best, [name] + best_path


if __name__ == "__main__":
    values = [4, 7, 2, 6, 8, 5, 9, 3]
    pruned = []
    result, path = alpha_beta(0, 0, True, values, -math.inf, math.inf, int(math.log2(len(values))), pruned)
    print(f"\nOptimal value at root A (MAX): {result}")
    print(f"Optimal path: {' -> '.join(path)}")
    print(f"Pruned branches ({len(pruned)}): {pruned}")


# ==================================================
# Example Output:
# ==================================================
# D (MAX) -> 7
# E (MAX) -> 6
# B (MIN) -> 6
# F (MAX) -> 8
# Pruned 3 under G (alpha=9, beta=8)
# G (MAX) -> 9
# C (MIN) -> 8
# A (MAX) -> 8
#
# Optimal value at root A (MAX): 8
# Optimal path: A -> C -> F -> 8
# Pruned branches (1): ['G: leaf 3 (alpha=9 >= beta=8)']
