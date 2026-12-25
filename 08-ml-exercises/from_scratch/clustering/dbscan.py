"""DBSCAN density-based clustering (pure NumPy)."""
import numpy as np

class DBSCAN:
    def __init__(self, eps=0.8, min_samples=4):
        self.eps, self.min_samples = eps, min_samples

    def fit_predict(self, X):
        X = np.asarray(X, float)
        n = len(X)
        labels = np.full(n, -1, dtype=int)
        visited = np.zeros(n, dtype=bool)
        cid = 0
        for i in range(n):
            if visited[i]:
                continue
            visited[i] = True
            nbrs = np.where(np.linalg.norm(X - X[i], axis=1) <= self.eps)[0].tolist()
            if len(nbrs) < self.min_samples:
                continue
            labels[i] = cid
            queue = list(nbrs)
            while queue:
                j = queue.pop(0)
                if not visited[j]:
                    visited[j] = True
                    n2 = np.where(np.linalg.norm(X - X[j], axis=1) <= self.eps)[0].tolist()
                    if len(n2) >= self.min_samples:
                        queue.extend(n2)
                if labels[j] == -1:
                    labels[j] = cid
            cid += 1
        return labels
