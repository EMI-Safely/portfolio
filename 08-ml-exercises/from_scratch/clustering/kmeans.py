"""K-Means clustering (pure NumPy)."""
import numpy as np

class KMeans:
    def __init__(self, k=3, max_iter=100, seed=42):
        self.k, self.max_iter, self.seed = k, max_iter, seed

    def fit_predict(self, X):
        rng = np.random.default_rng(self.seed)
        X = np.asarray(X, float)
        centroids = X[rng.choice(len(X), self.k, replace=False)]
        for _ in range(self.max_iter):
            dists = np.linalg.norm(X[:, None] - centroids[None, :], axis=2)
            labels = np.argmin(dists, axis=1)
            new_c = np.array([X[labels == i].mean(0) if np.any(labels == i) else centroids[i] for i in range(self.k)])
            if np.allclose(new_c, centroids):
                break
            centroids = new_c
        self.centroids = centroids
        self.inertia_ = float(np.sum((X - centroids[labels]) ** 2))
        return labels
