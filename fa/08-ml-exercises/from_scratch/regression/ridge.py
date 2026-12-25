"""Ridge Regression (L2-regularized closed-form OLS, pure NumPy)."""
import numpy as np

class RidgeRegression:
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, float).ravel()
        Xb = np.column_stack([np.ones(len(X)), X])
        I = np.eye(Xb.shape[1]); I[0, 0] = 0.0  # do not penalize intercept
        w = np.linalg.solve(Xb.T @ Xb + self.alpha * I, Xb.T @ y)
        self.intercept, self.coef = float(w[0]), w[1:]
        return self

    def predict(self, X):
        return np.asarray(X, float) @ self.coef + self.intercept
