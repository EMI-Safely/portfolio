"""Stochastic Gradient Descent for linear least squares (pure NumPy)."""
import numpy as np

def stochastic_gradient_descent(X, y, lr=0.02, epochs=25, seed=42):
    rng = np.random.default_rng(seed)
    X, y = np.asarray(X, float), np.asarray(y, float).ravel()
    n, d = X.shape
    w, hist = np.zeros(d), []
    for _ in range(epochs):
        for i in rng.permutation(n):
            err = float(X[i] @ w - y[i])
            w -= lr * 2.0 * err * X[i]
        hist.append(float(np.mean((X @ w - y) ** 2)))
    return w, hist
