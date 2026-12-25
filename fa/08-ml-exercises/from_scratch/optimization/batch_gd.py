"""Batch Gradient Descent for linear least squares (pure NumPy)."""
import numpy as np

def batch_gradient_descent(X, y, lr=0.05, steps=200):
    X, y = np.asarray(X, float), np.asarray(y, float).ravel()
    n, d = X.shape
    w, hist = np.zeros(d), []
    for _ in range(steps):
        err = X @ w - y
        hist.append(float(np.mean(err ** 2)))
        w -= lr * (2.0 / n) * (X.T @ err)
    return w, hist
