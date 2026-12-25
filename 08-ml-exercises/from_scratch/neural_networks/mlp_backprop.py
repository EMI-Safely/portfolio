"""2-Layer MLP with manual Backpropagation (CPU, pure NumPy)."""
import numpy as np

class MLPBackprop:
    def __init__(self, n_in, n_hidden=8, lr=0.5, epochs=400, seed=42):
        rng = np.random.default_rng(seed)
        self.W1 = rng.normal(0, 0.5, (n_in, n_hidden))
        self.b1 = np.zeros((1, n_hidden))
        self.W2 = rng.normal(0, 0.5, (n_hidden, 1))
        self.b2 = np.zeros((1, 1))
        self.lr, self.epochs = lr, epochs

    @staticmethod
    def _sig(z):
        return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))

    def fit(self, X, y):
        X = np.asarray(X, float)
        y = np.asarray(y, float).reshape(-1, 1)
        self.losses_ = []
        for _ in range(self.epochs):
            h = self._sig(X @ self.W1 + self.b1)
            o = self._sig(h @ self.W2 + self.b2)
            loss = float(-np.mean(y * np.log(o + 1e-8) + (1 - y) * np.log(1 - o + 1e-8)))
            self.losses_.append(loss)
            do = (o - y) / len(X)
            dW2, db2 = h.T @ do, do.sum(0, keepdims=True)
            dh = (do @ self.W2.T) * h * (1 - h)
            dW1, db1 = X.T @ dh, dh.sum(0, keepdims=True)
            self.W2 -= self.lr * dW2; self.b2 -= self.lr * db2
            self.W1 -= self.lr * dW1; self.b1 -= self.lr * db1
        return self

    def predict(self, X):
        h = self._sig(np.asarray(X, float) @ self.W1 + self.b1)
        return (self._sig(h @ self.W2 + self.b2).ravel() >= 0.5).astype(int)
