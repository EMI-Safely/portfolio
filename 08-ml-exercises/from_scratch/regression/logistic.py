"""Binary Logistic Regression via gradient descent (pure NumPy)."""
import numpy as np

class LogisticRegression:
    def __init__(self, lr=0.1, steps=800):
        self.lr, self.steps = lr, steps

    @staticmethod
    def _sigmoid(z):
        return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float).ravel()
        n, d = X.shape
        self.w, self.b = np.zeros(d), 0.0
        for _ in range(self.steps):
            p = self._sigmoid(X @ self.w + self.b)
            self.w -= self.lr * (X.T @ (p - y)) / n
            self.b -= self.lr * np.mean(p - y)
        return self

    def predict_proba(self, X):
        return self._sigmoid(np.asarray(X, float) @ self.w + self.b)

    def predict(self, X):
        return (self.predict_proba(X) >= 0.5).astype(int)
