AI LAB SEM EXAM - LIBRARY INSTALLATION INSTRUCTIONS (JUPYTER / ANACONDA / TERMINAL)
=================================================================================

Some programs only use Python's built-in libraries and run immediately without
installing anything. Others need external libraries installed BEFORE you run them.

1. FILES THAT NEED NO EXTRA LIBRARIES (Run Directly)
----------------------------------------------------
  - 01_a_star_search.py
  - 02_breadth_first_search.py
  - 03_best_first_search.py
  - 04_water_jug.py
  - 05_tic_tac_toe_human_vs_human.py
  - 07_minimax.py
  - 08_alpha_beta_pruning.py
  - 11_bayesian_network_enumeration.py
  - 13_fuzzy_set_operations.py


2. FILES THAT NEED EXTERNAL LIBRARIES
-------------------------------------
  - 06_tic_tac_toe_computer_vs_computer.py : numpy
  - 09_gaussian_naive_bayes_scratch.py     : numpy, scikit-learn
  - 10_decision_tree_scratch.py            : numpy, scikit-learn
  - 12_genetic_algorithm.py                : numpy, geneticalgorithm, matplotlib
  - 14_breast_cancer_decision_tree.py      : numpy, scikit-learn, matplotlib


3. HOW TO INSTALL IN JUPYTER / ANACONDA NOTEBOOK
------------------------------------------------
Paste the command into the FIRST cell of your notebook and run it BEFORE writing
or running your program code.

Install all required libraries at once:
  !pip install numpy scikit-learn matplotlib geneticalgorithm

Or install only the library you need for your question:
  !pip install numpy
  !pip install scikit-learn
  !pip install matplotlib
  !pip install geneticalgorithm

Note: For scikit-learn, the pip package name is "scikit-learn", even though
in Python code you write "import sklearn" or "from sklearn...".

Tip: If Anaconda has multiple environments and "ModuleNotFoundError" still appears
after installing, use "%pip install <name>" instead of "!pip install <name>",
then go to Kernel -> Restart Kernel and re-run your code cell.


4. HOW TO INSTALL IN TERMINAL / ANACONDA PROMPT (IF RUNNING .py FILES)
----------------------------------------------------------------------
  pip install numpy scikit-learn matplotlib geneticalgorithm

(Or install individually: pip install <package-name>)


5. QUICK JUPYTER NOTEBOOK TIPS (IF PASTING .py CODE INTO A CELL)
----------------------------------------------------------------
  - All 14 scripts work as-is inside Jupyter Notebook cells (no "__file__" paths
    or CSV uploads required).

  - 14_breast_cancer_decision_tree.py and 12_genetic_algorithm.py call plt.show(),
    so their plots render inline directly under the cell in Jupyter Notebook.

  - Remember: "!pip install ..." only works inside Jupyter/Colab cells.
    Do NOT keep "!pip install ..." inside a normal .py script (it causes a SyntaxError).
