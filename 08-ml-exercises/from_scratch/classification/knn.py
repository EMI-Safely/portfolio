"""k-Nearest Neighbors classifier (pure NumPy)."""
import numpy as np

class KNNClassifier:
    def __init__(self, k=5):
        self.k = k

    def fit(self, X, y):
        self.X, self.y = np.asarray(X, float), np.asarray(y, int).ravel()
        return self

    def predict(self, X):
        X = np.asarray(X, float)
        preds = []
        for x in X:
            idx = np.argsort(np.linalg.norm(self.X - x, axis=1))[:self.k]
            vals, cnts = np.unique(self.y[idx], return_counts=True)
            preds.append(vals[np.argmax(cnts)])
        return np.array(preds)
