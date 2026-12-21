# Question 10: Construct a Decision Tree classification model from scratch using Python and a suitable dataset. Implement the necessary splitting mechanism, generate the decision tree, and demonstrate its ability to classify unseen instances.
# Uses diabetes.csv (matching ai-python/last-codes/3.decision-tree.py) with load_diabetes() fallback.

import os
import numpy as np
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn import metrics


def entropy(y):
    _, counts = np.unique(y, return_counts=True)
    probs = counts / len(y)
    return -np.sum(probs * np.log2(probs))


def best_split(X, y):
    base_ent, best_gain, best_feat, best_thr = entropy(y), -1.0, None, None
    for feat in range(X.shape[1]):
        for thr in np.unique(X[:, feat]):
            left = X[:, feat] <= thr
            right = ~left
            if not left.any() or not right.any():
                continue
            w_ent = (left.sum() * entropy(y[left]) + right.sum() * entropy(y[right])) / len(y)
            gain = base_ent - w_ent
            if gain > best_gain:
                best_gain, best_feat, best_thr = gain, feat, float(thr)
    return best_feat, best_thr, best_gain


def build_tree(X, y, max_depth=3, depth=0):
    vals, counts = np.unique(y, return_counts=True)
    if len(vals) == 1 or depth == max_depth:
        return int(vals[np.argmax(counts)])
    feat, thr, gain = best_split(X, y)
    if feat is None or gain <= 0:
        return int(vals[np.argmax(counts)])
    left = X[:, feat] <= thr
    return {"feat": feat, "thr": thr, "left": build_tree(X[left], y[left], max_depth, depth + 1), "right": build_tree(X[~left], y[~left], max_depth, depth + 1)}


def predict_one(tree, x):
    if not isinstance(tree, dict):
        return tree
    return predict_one(tree["left"] if x[tree["feat"]] <= tree["thr"] else tree["right"], x)


def print_tree(tree, names, indent=""):
    if not isinstance(tree, dict):
        print(f"{indent}-> Class {tree}")
        return
    print(f"{indent}if {names[tree['feat']]} <= {tree['thr']:.2f}:")
    print_tree(tree["left"], names, indent + "  ")
    print(f"{indent}else:")
    print_tree(tree["right"], names, indent + "  ")


if __name__ == "__main__":
    csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "diabetes.csv")
    if os.path.exists(csv_path):
        cols = ["pregnant", "glucose", "bp", "skin", "insulin", "bmi", "pedigree", "age", "label"]
        df = pd.read_csv(csv_path, header=None, names=cols)
        feat_names = ["pregnant", "insulin", "bmi", "age", "glucose", "bp", "pedigree"]
        X, y = df[feat_names].to_numpy(float), df["label"].to_numpy(int)
    else:
        d = load_diabetes()
        feat_names, X, y = list(d.feature_names), d.data, (d.target >= np.median(d.target)).astype(int)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
    tree = build_tree(X_train, y_train, max_depth=3)
    print_tree(tree, feat_names)

    y_pred = np.array([predict_one(tree, row) for row in X_test])
    print(f"\nAccuracy: {metrics.accuracy_score(y_test, y_pred):.4f}")
    print("Unseen sample:", {k: round(float(v), 3) for k, v in zip(feat_names, X_test[0])}, "-> Predicted:", y_pred[0], "| Actual:", y_test[0])


# ==================================================
# Example Output:
# ==================================================
# if glucose <= 127.00:
#   if bmi <= 26.40:
#     if bmi <= 0.00:
#       -> Class 0
#     else:
#       -> Class 0
#   else:
#     if age <= 27.00:
#       -> Class 0
#     else:
#       -> Class 0
# else:
#   if bmi <= 28.00:
#     if glucose <= 145.00:
#       -> Class 0
#     else:
#       -> Class 0
#   else:
#     if glucose <= 158.00:
#       -> Class 1
#     else:
#       -> Class 1
#
# Accuracy: 0.7706
# Unseen sample: {'pregnant': 7.0, 'insulin': 135.0, 'bmi': 26.0, 'age': 51.0, 'glucose': 136.0, 'bp': 74.0, 'pedigree': 0.647} -> Predicted: 0 | Actual: 0
