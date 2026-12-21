# Question 13: Write a Python program to demonstrate fundamental operations on fuzzy sets. Implement and illustrate Union, Intersection, Complement, Cartesian Product, and Max-Min Composition. Display the resulting fuzzy sets and relation matrices for the respective operations.
# Matches ai-python/last-codes/5.fuzzy-set.py and ai-python/pca-2/q8_fuzzy_sets.py.

A = [0.2, 0.4, 0.6, 0.8]
B = [0.3, 0.5, 0.7, 0.9]
R = [[0.2, 0.7, 0.5], [0.6, 0.4, 0.8]]
S = [[0.5, 0.9], [0.7, 0.3], [0.6, 0.8]]


def fuzzy_union(A, B):
    return [max(a, b) for a, b in zip(A, B)]


def fuzzy_intersection(A, B):
    return [min(a, b) for a, b in zip(A, B)]


def fuzzy_complement(A):
    return [round(1 - a, 4) for a in A]


def fuzzy_difference(A, B):
    return [round(min(a, 1 - b), 4) for a, b in zip(A, B)]


def cartesian_product(A, B):
    return [[min(a, b) for b in B] for a in A]


def max_min_composition(R, S):
    return [
        [max(min(R[i][k], S[k][j]) for k in range(len(S))) for j in range(len(S[0]))]
        for i in range(len(R))
    ]


if __name__ == "__main__":
    print("Fuzzy Set A:", A)
    print("Fuzzy Set B:", B)
    print("1. Union:", fuzzy_union(A, B))
    print("2. Intersection:", fuzzy_intersection(A, B))
    print("3. Complement of A:", fuzzy_complement(A))
    print("4. Difference (A - B):", fuzzy_difference(A, B))
    print("5. Cartesian Product:")
    for row in cartesian_product(A, B):
        print("  ", row)
    print("6. Max-Min Composition (R o S):")
    for row in max_min_composition(R, S):
        print("  ", row)


# ==================================================
# Example Output:
# ==================================================
# Fuzzy Set A: [0.2, 0.4, 0.6, 0.8]
# Fuzzy Set B: [0.3, 0.5, 0.7, 0.9]
# 1. Union: [0.3, 0.5, 0.7, 0.9]
# 2. Intersection: [0.2, 0.4, 0.6, 0.8]
# 3. Complement of A: [0.8, 0.6, 0.4, 0.2]
# 4. Difference (A - B): [0.2, 0.4, 0.3, 0.1]
# 5. Cartesian Product:
#    [0.2, 0.2, 0.2, 0.2]
#    [0.3, 0.4, 0.4, 0.4]
#    [0.3, 0.5, 0.6, 0.6]
#    [0.3, 0.5, 0.7, 0.8]
# 6. Max-Min Composition (R o S):
#    [0.7, 0.5]
#    [0.6, 0.8]
