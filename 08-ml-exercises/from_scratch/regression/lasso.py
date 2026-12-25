"""Lasso Regression (L1-regularized subgradient descent, pure NumPy)."""
import numpy as np

class LassoRegression:
    def __init__(self, alpha=0.1, lr=0.02, steps=1000):
        self.alpha, self.lr, self.steps = alpha, lr, steps

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float).ravel()
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        for _ in range(self.steps):
            err = (X @ self.w + self.b) - y
            self.w -= self.lr * ((X.T @ err) / n + self.alpha * np.sign(self.w))
            self.b -= self.lr * err.mean()
        return self

    def predict(self, X):
        return np.asarray(X, float) @ self.w + self.b
