# Question 14: Develop a machine learning application using the Breast Cancer dataset available in sklearn.datasets to classify tumors as malignant or benign. Perform data preprocessing, divide the dataset into training and testing subsets, train a Decision Tree classifier, and evaluate its predictive performance using suitable evaluation metrics. Visualize the constructed decision tree and interpret its major decision rules and feature-based splits.

import os
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn import metrics

data = load_breast_cancer()
X, y = data.data, data.target
features = [str(f) for f in data.feature_names]
classes = [str(c) for c in data.target_names]

# Preprocessing check (missing values)
print(f"Samples: {X.shape[0]}, Features: {X.shape[1]}, Missing: {int(np.isnan(X).sum())}")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

clf = DecisionTreeClassifier(criterion="entropy", max_depth=4, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

print(f"Accuracy: {metrics.accuracy_score(y_test, y_pred) * 100:.2f}%")
print("Confusion Matrix:\n", metrics.confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", metrics.classification_report(y_test, y_pred, target_names=classes, digits=4))
print("Decision Tree Rules:\n" + export_text(clf, feature_names=features, class_names=classes, decimals=3))

top = sorted(zip(features, clf.feature_importances_), key=lambda x: x[1], reverse=True)[:3]
print("Top Features:", [(n, round(float(s), 4)) for n, s in top])
root_f, root_t = features[clf.tree_.feature[0]], clf.tree_.threshold[0]
print(f"Root split: '{root_f}' <= {root_t:.3f} separates mostly benign (left) vs malignant (right).")

out_img = os.path.join(os.path.dirname(os.path.abspath(__file__)), "breast_cancer_decision_tree.png")
plt.figure(figsize=(18, 9))
plot_tree(clf, feature_names=features, class_names=classes, filled=True, rounded=True, fontsize=8)
plt.tight_layout()
plt.savefig(out_img, dpi=150)
plt.close()
print("Saved tree plot:", out_img)


# ==================================================
# Example Output:
# ==================================================
# Samples: 569, Features: 30, Missing: 0
# Accuracy: 93.86%
# Confusion Matrix:
#  [[39  3]
#  [ 4 68]]
#
# Classification Report:
#                precision    recall  f1-score   support
#
#    malignant     0.9070    0.9286    0.9176        42
#       benign     0.9577    0.9444    0.9510        72
#
#     accuracy                         0.9386       114
#    macro avg     0.9324    0.9365    0.9343       114
# weighted avg     0.9390    0.9386    0.9387       114
#
# Decision Tree Rules:
# |--- worst radius <= 16.795
# |   |--- worst concave points <= 0.136
# |   |   |--- area error <= 38.605
# |   |   |   |--- worst texture <= 29.985
# |   |   |   |   |--- class: benign
# |   |   |   |--- worst texture >  29.985
# |   |   |   |   |--- class: benign
# |   |   |--- area error >  38.605
# |   |   |   |--- texture error <= 2.007
# |   |   |   |   |--- class: benign
# |   |   |   |--- texture error >  2.007
# |   |   |   |   |--- class: malignant
# |   |--- worst concave points >  0.136
# |   |   |--- worst texture <= 27.385
# |   |   |   |--- worst concave points <= 0.181
# |   |   |   |   |--- class: benign
# |   |   |   |--- worst concave points >  0.181
# |   |   |   |   |--- class: malignant
# |   |   |--- worst texture >  27.385
# |   |   |   |--- class: malignant
# |--- worst radius >  16.795
# |   |--- texture error <= 0.473
# |   |   |--- class: benign
# |   |--- texture error >  0.473
# |   |   |--- worst concavity <= 0.191
# |   |   |   |--- mean texture <= 21.350
# |   |   |   |   |--- class: benign
# |   |   |   |--- mean texture >  21.350
# |   |   |   |   |--- class: malignant
# |   |   |--- worst concavity >  0.191
# |   |   |   |--- class: malignant
#
# Top Features: [('worst radius', 0.6317), ('worst concave points', 0.1752), ('texture error', 0.075)]
# Root split: 'worst radius' <= 16.795 separates mostly benign (left) vs malignant (right).
# Saved tree plot: C:\Users\prana\Downloads\coding\5th-sem\AI-SEM-EXAM\breast_cancer_decision_tree.png
