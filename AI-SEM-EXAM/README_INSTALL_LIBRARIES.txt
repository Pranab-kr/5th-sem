INSTALL GUIDE (JUPYTER / ANACONDA)
==================================

Run this in the first cell BEFORE your code:

  !pip install numpy scikit-learn matplotlib geneticalgorithm

Per file:
  06_tic_tac_toe_computer_vs_computer.py : !pip install numpy
  09_gaussian_naive_bayes_scratch.py     : !pip install numpy scikit-learn
  10_decision_tree_scratch.py            : !pip install numpy scikit-learn
  12_genetic_algorithm.py                : !pip install numpy geneticalgorithm matplotlib
  14_breast_cancer_decision_tree.py      : !pip install numpy scikit-learn matplotlib

All other files (01-05, 07, 08, 11, 13) need NO install.

Notes:
  - In terminal/Anaconda Prompt, drop the "!" (use: pip install ...).
  - If import still fails, run "%pip install <name>" and restart the kernel.
  - Do NOT paste "!pip install ..." inside a .py file.
  - No CSV files are needed.
