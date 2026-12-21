# Question 9: Implement a Gaussian Naive Bayes classification algorithm from scratch using Python. Apply the classifier to a suitable dataset, calculate the required probability distributions, and evaluate its classification performance.
# Uses sklearn.datasets.load_iris() (matching ai-python/last-codes/2.gaussian-naive-bayes.py).

import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn import metrics


class GaussianNBScratch:
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.priors = {c: np.mean(y == c) for c in self.classes}
        self.means = {c: np.mean(X[y == c], axis=0) for c in self.classes}
        self.vars = {c: np.var(X[y == c], axis=0) + 1e-9 for c in self.classes}

    def _log_pdf(self, x, mean, var):
        return -0.5 * (np.log(2 * np.pi * var) + ((x - mean) ** 2) / var)

    def predict(self, X):
        preds = []
        for x in X:
            scores = [
                np.log(self.priors[c]) + np.sum(self._log_pdf(x, self.means[c], self.vars[c]))
                for c in self.classes
            ]
            preds.append(self.classes[int(np.argmax(scores))])
        return np.array(preds)


if __name__ == "__main__":
    iris = load_iris()
    X_train, X_test, y_train, y_test = train_test_split(
        iris.data, iris.target, test_size=0.4, random_state=1
    )
    gnb = GaussianNBScratch()
    gnb.fit(X_train, y_train)
    y_pred = gnb.predict(X_test)

    for c in gnb.classes:
        print(f"Class {iris.target_names[c]}: prior={gnb.priors[c]:.3f}, mean={np.round(gnb.means[c], 2)}, var={np.round(gnb.vars[c], 2)}")
    print(f"\nGaussian Naive Bayes model accuracy (in %): {metrics.accuracy_score(y_test, y_pred) * 100:.2f}")
    print("Confusion Matrix:\n", metrics.confusion_matrix(y_test, y_pred))


# ==================================================
# Example Output:
# ==================================================
# Class setosa: prior=0.344, mean=[4.9  3.34 1.47 0.23], var=[0.1  0.15 0.03 0.01]
# Class versicolor: prior=0.322, mean=[5.96 2.71 4.21 1.29], var=[0.29 0.11 0.25 0.04]
# Class virginica: prior=0.333, mean=[6.38 3.   5.41 2.02], var=[0.3  0.07 0.21 0.09]
#
# Gaussian Naive Bayes model accuracy (in %): 95.00
# Confusion Matrix:
#  [[19  0  0]
#  [ 0 19  2]
#  [ 0  1 19]]
