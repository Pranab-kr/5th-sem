# Question 12: Design and implement a basic Genetic Algorithm in Python to find the maximum value of the objective function f(x) = -(x + 3)^2, considering the search space x in [0, 10]. Implement population initialization, fitness evaluation, selection, crossover, and mutation, and report the best solution obtained.
# Uses geneticalgorithm library (matching ai-python/pca-2/q3_math_function_ga.py).

import numpy as np
from geneticalgorithm import geneticalgorithm as ga


# geneticalgorithm minimizes the function, so minimize -f(x) = (x + 3)^2 to maximize f(x) = -(x + 3)^2
def f(X):
    return (X[0] + 3) ** 2


if __name__ == "__main__":
    np.random.seed(42)
    varbound = np.array([[0, 10]])
    params = {
        "max_num_iteration": 50,
        "population_size": 30,
        "mutation_probability": 0.1,
        "elit_ratio": 0.05,
        "crossover_probability": 0.8,
        "parents_portion": 0.3,
        "crossover_type": "uniform",
        "max_iteration_without_improv": None,
    }
    model = ga(
        function=f,
        dimension=1,
        variable_type="real",
        variable_boundaries=varbound,
        algorithm_parameters=params,
        convergence_curve=True,
        progress_bar=False,
    )
    model.run()

    best_x = model.output_dict["variable"][0]
    best_fx = -model.output_dict["function"]
    print(f"\nBest solution x = {best_x:.6f}")
    print(f"Maximum f(x) = -(x + 3)^2 = {best_fx:.6f}")


# ==================================================
# Example Output:
# ==================================================
#  The best solution found:
#  [0.02317548]
#
#  Objective function:
#  9.139589977117943
#
# Best solution x = 0.023175
# Maximum f(x) = -(x + 3)^2 = -9.139590
# (Also displays the convergence curve graph of minimized (x + 3)^2 -> 9.0 inline in Jupyter or in a popup window.)
