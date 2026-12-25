"""Simple Linear Regression via closed-form OLS (pure NumPy)."""
import numpy as np

class SimpleLinearRegression:
    def fit(self, x, y):
        x, y = np.asarray(x, float).ravel(), np.asarray(y, float).ravel()
        xm, ym = x.mean(), y.mean()
        self.slope = float(np.sum((x - xm) * (y - ym)) / np.sum((x - xm) ** 2))
        self.intercept = float(ym - self.slope * xm)
        return self

    def predict(self, x):
        return self.slope * np.asarray(x, float).ravel() + self.intercept
