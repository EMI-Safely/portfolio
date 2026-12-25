"""Rosenblatt Perceptron binary classifier (pure NumPy)."""
import numpy as np

class Perceptron:
    def __init__(self, lr=0.1, epochs=40):
        self.lr, self.epochs = lr, epochs

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, int).ravel()
        self.w, self.b = np.zeros(X.shape[1]), 0.0
        for _ in range(self.epochs):
            for xi, yi in zip(X, y):
                pred = 1 if (np.dot(xi, self.w) + self.b) >= 0 else 0
                upd = self.lr * (yi - pred)
                self.w += upd * xi
                self.b += upd
        return self

    def predict(self, X):
        return ((np.asarray(X, float) @ self.w + self.b) >= 0).astype(int)
