"""Multiple Linear Regression via Normal Equation (pure NumPy)."""
import numpy as np

class MultipleLinearRegression:
    def fit(self, X, y):
        Xb = np.column_stack([np.ones(len(X)), np.asarray(X, float)])
        w = np.linalg.lstsq(Xb, np.asarray(y, float).ravel(), rcond=None)[0]
        self.intercept, self.coef = float(w[0]), w[1:]
        return self

    def predict(self, X):
        return np.asarray(X, float) @ self.coef + self.intercept
