"""Elastic Net Regression (L1 + L2 penalty, pure NumPy)."""
import numpy as np

class ElasticNet:
    def __init__(self, alpha=0.1, l1_ratio=0.5, lr=0.02, steps=1000):
        self.alpha, self.l1_ratio, self.lr, self.steps = alpha, l1_ratio, lr, steps

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float).ravel()
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        l1 = self.alpha * self.l1_ratio
        l2 = self.alpha * (1.0 - self.l1_ratio)
        for _ in range(self.steps):
            err = (X @ self.w + self.b) - y
            grad = (X.T @ err) / n + l1 * np.sign(self.w) + l2 * self.w
            self.w -= self.lr * grad
            self.b -= self.lr * err.mean()
        return self

    def predict(self, X):
        return np.asarray(X, float) @ self.w + self.b
