# Question 11: Develop a Python program to perform exact probabilistic inference using the enumeration technique in a Bayesian Network consisting of three binary random variables arranged as A -> B -> C. Define appropriate Conditional Probability Tables (CPTs) and calculate the posterior probability P(A = True | C = True).
# Matches ai-python/pca-2/q7_bayesian_network.py (also covers Conditional Probability).

VARIABLES = ["A", "B", "C"]
PARENTS = {"A": [], "B": ["A"], "C": ["B"]}
CPTS = {
    "A": {(): 0.3},
    "B": {(True,): 0.8, (False,): 0.2},
    "C": {(True,): 0.9, (False,): 0.1},
}


def prob_given_parents(var, val, evidence):
    p_true = CPTS[var][tuple(evidence[p] for p in PARENTS[var])]
    return p_true if val else (1.0 - p_true)


def enumerate_all(variables, evidence):
    if not variables:
        return 1.0
    first, rest = variables[0], variables[1:]
    if first in evidence:
        return prob_given_parents(first, evidence[first], evidence) * enumerate_all(rest, evidence)
    return sum(
        prob_given_parents(first, val, {**evidence, first: val}) * enumerate_all(rest, {**evidence, first: val})
        for val in (True, False)
    )


def enumeration_ask(query_var, evidence):
    dist = {val: enumerate_all(VARIABLES, {**evidence, query_var: val}) for val in (True, False)}
    norm = sum(dist.values())
    return {val: p / norm for val, p in dist.items()}, dist


if __name__ == "__main__":
    posterior, unnorm = enumeration_ask("A", {"C": True})
    print("CPTs: P(A=T)=0.3, P(B=T|A=T)=0.8, P(B=T|A=F)=0.2, P(C=T|B=T)=0.9, P(C=T|B=F)=0.1")
    print(f"P(A=True,  C=True) = {unnorm[True]:.6f}")
    print(f"P(A=False, C=True) = {unnorm[False]:.6f}")
    print(f"P(C=True)          = {unnorm[True] + unnorm[False]:.6f}")
    print(f"P(A = True | C = True) = {posterior[True]:.6f}")


# ==================================================
# Example Output:
# ==================================================
# CPTs: P(A=T)=0.3, P(B=T|A=T)=0.8, P(B=T|A=F)=0.2, P(C=T|B=T)=0.9, P(C=T|B=F)=0.1
# P(A=True,  C=True) = 0.222000
# P(A=False, C=True) = 0.182000
# P(C=True)          = 0.404000
# P(A = True | C = True) = 0.549505
