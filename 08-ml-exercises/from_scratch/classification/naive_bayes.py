"""Gaussian Naive Bayes classifier (pure NumPy)."""
import numpy as np

class GaussianNB:
    def fit(self, X, y):
        X, y = np.asarray(X, float), np.asarray(y, int).ravel()
        self.classes = np.unique(y)
        self.params = {}
        for c in self.classes:
            Xc = X[y == c]
            self.params[c] = (Xc.mean(0), Xc.var(0) + 1e-6, len(Xc) / len(X))
        return self

    def predict(self, X):
        X = np.asarray(X, float)
        scores = []
        for c in self.classes:
            mu, var, prior = self.params[c]
            ll = -0.5 * np.sum(np.log(2 * np.pi * var) + ((X - mu) ** 2) / var, axis=1)
            scores.append(ll + np.log(prior))
        return self.classes[np.argmax(np.vstack(scores), axis=0)]
