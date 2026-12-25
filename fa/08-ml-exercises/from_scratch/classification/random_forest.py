"""Light Random Forest (bagged DecisionTree ensemble, pure NumPy)."""
import numpy as np
from .decision_tree import DecisionTree

class RandomForest:
    def __init__(self, n_trees=9, max_depth=4, seed=42):
        self.n_trees, self.max_depth, self.seed = n_trees, max_depth, seed

    def fit(self, X, y):
        rng = np.random.default_rng(self.seed)
        X, y = np.asarray(X, float), np.asarray(y, int).ravel()
        n = len(X)
        self.trees = []
        for _ in range(self.n_trees):
            idx = rng.integers(0, n, size=n)
            self.trees.append(DecisionTree(max_depth=self.max_depth).fit(X[idx], y[idx]))
        return self

    def predict(self, X):
        all_preds = np.vstack([t.predict(X) for t in self.trees])
        out = []
        for col in all_preds.T:
            vals, cnts = np.unique(col, return_counts=True)
            out.append(vals[np.argmax(cnts)])
        return np.array(out)
