"""Newton's Method for binary logistic regression (pure NumPy)."""
import numpy as np

def newtons_logistic(X, y, steps=8):
    X, y = np.asarray(X, float), np.asarray(y, float).ravel()
    w, hist = np.zeros(X.shape[1]), []
    for _ in range(steps):
        p = 1.0 / (1.0 + np.exp(-np.clip(X @ w, -30, 30)))
        hist.append(float(-np.mean(y * np.log(p + 1e-8) + (1 - y) * np.log(1 - p + 1e-8))))
        grad = X.T @ (p - y) / len(X)
        W = np.diag(p * (1 - p))
        H = (X.T @ W @ X) / len(X) + 1e-4 * np.eye(X.shape[1])
        w -= np.linalg.solve(H, grad)
    return w, hist
