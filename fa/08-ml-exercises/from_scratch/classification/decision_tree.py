"""Simple Gini Decision Tree classifier (pure NumPy)."""
import numpy as np

class DecisionTree:
    def __init__(self, max_depth=4, min_samples=2):
        self.max_depth, self.min_samples = max_depth, min_samples

    @staticmethod
    def _gini(y):
        if len(y) == 0:
            return 0.0
        _, cnts = np.unique(y, return_counts=True)
        p = cnts / len(y)
        return 1.0 - float(np.sum(p * p))

    def _build(self, X, y, depth):
        vals, cnts = np.unique(y, return_counts=True)
        if depth >= self.max_depth or len(vals) == 1 or len(y) < self.min_samples:
            return ("leaf", int(vals[np.argmax(cnts)]))
        best = (self._gini(y), None, None)
        for j in range(X.shape[1]):
            for thr in np.unique(X[:, j]):
                m = X[:, j] <= thr
                if m.all() or (~m).all():
                    continue
                g = (m.sum() * self._gini(y[m]) + (~m).sum() * self._gini(y[~m])) / len(y)
                if g < best[0]:
                    best = (g, j, float(thr))
        if best[1] is None:
            return ("leaf", int(vals[np.argmax(cnts)]))
        j, thr = best[1], best[2]
        m = X[:, j] <= thr
        return ("node", j, thr, self._build(X[m], y[m], depth + 1), self._build(X[~m], y[~m], depth + 1))

    def fit(self, X, y):
        self.root = self._build(np.asarray(X, float), np.asarray(y, int).ravel(), 0)
        return self

    def _pred_one(self, node, x):
        while node[0] == "node":
            _, j, thr, left, right = node
            node = left if x[j] <= thr else right
        return node[1]

    def predict(self, X):
        return np.array([self._pred_one(self.root, x) for x in np.asarray(X, float)])
