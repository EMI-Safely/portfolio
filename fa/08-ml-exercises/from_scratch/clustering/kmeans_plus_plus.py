"""K-Means++ clustering with distance-weighted seeding (pure NumPy)."""
import numpy as np

class KMeansPlusPlus:
    def __init__(self, k=3, max_iter=100, seed=42):
        self.k, self.max_iter, self.seed = k, max_iter, seed

    def _init_centroids(self, X, rng):
        c = [X[rng.integers(len(X))]]
        for _ in range(1, self.k):
            d2 = np.min([np.sum((X - ci) ** 2, axis=1) for ci in c], axis=0)
            p = d2 / (d2.sum() + 1e-12)
            c.append(X[rng.choice(len(X), p=p)])
        return np.array(c)

    def fit_predict(self, X):
        rng = np.random.default_rng(self.seed)
        X = np.asarray(X, float)
        centroids = self._init_centroids(X, rng)
        for _ in range(self.max_iter):
            labels = np.argmin(np.linalg.norm(X[:, None] - centroids[None, :], axis=2), axis=1)
            new_c = np.array([X[labels == i].mean(0) if np.any(labels == i) else centroids[i] for i in range(self.k)])
            if np.allclose(new_c, centroids):
                break
            centroids = new_c
        self.centroids = centroids
        self.inertia_ = float(np.sum((X - centroids[labels]) ** 2))
        return labels
