"""Polynomial Regression using Vandermonde expansion + OLS (pure NumPy)."""
import numpy as np

class PolynomialRegression:
    def __init__(self, degree=2):
        self.degree = degree

    def _expand(self, x):
        x = np.asarray(x, float).ravel()
        return np.column_stack([x ** d for d in range(self.degree + 1)])

    def fit(self, x, y):
        self.w = np.linalg.lstsq(self._expand(x), np.asarray(y, float).ravel(), rcond=None)[0]
        return self

    def predict(self, x):
        return self._expand(x) @ self.w
