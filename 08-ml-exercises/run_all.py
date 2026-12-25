#!/usr/bin/env python3
"""Smoke-test all 20 from-scratch Python/NumPy models (ZERO scikit-learn, ZERO notebooks)."""
import json
import numpy as np

from from_scratch.regression.simple_linear import SimpleLinearRegression
from from_scratch.regression.multiple_linear import MultipleLinearRegression
from from_scratch.regression.polynomial import PolynomialRegression
from from_scratch.regression.ridge import RidgeRegression
from from_scratch.regression.lasso import LassoRegression
from from_scratch.regression.elastic_net import ElasticNet
from from_scratch.regression.logistic import LogisticRegression
from from_scratch.classification.knn import KNNClassifier
from from_scratch.classification.naive_bayes import GaussianNB
from from_scratch.classification.decision_tree import DecisionTree
from from_scratch.classification.random_forest import RandomForest
from from_scratch.clustering.kmeans import KMeans
from from_scratch.clustering.kmeans_plus_plus import KMeansPlusPlus
from from_scratch.clustering.dbscan import DBSCAN
from from_scratch.neural_networks.perceptron import Perceptron
from from_scratch.neural_networks.mlp_backprop import MLPBackprop
from from_scratch.neural_networks.adam import Adam
from from_scratch.optimization.batch_gd import batch_gradient_descent
from from_scratch.optimization.sgd import stochastic_gradient_descent
from from_scratch.optimization.newtons_method import newtons_logistic

def r2_score(y, yhat):
    return float(1.0 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2))

def main():
    rng = np.random.default_rng(7)
    # 1) Regression synthetic data
    x1 = np.linspace(-3, 3, 120)
    y1 = 2.5 * x1 - 1.0 + rng.normal(0, 0.7, len(x1))
    yp = 0.8 * x1**2 - 1.2 * x1 + 0.5 + rng.normal(0, 0.6, len(x1))
    Xr = rng.normal(0, 1, (140, 3))
    yr = Xr @ np.array([2.0, -1.5, 0.8]) + 1.0 + rng.normal(0, 0.5, 140)

    reg_scores = {
        "Simple Lin": round(r2_score(y1, SimpleLinearRegression().fit(x1, y1).predict(x1)), 3),
        "Multi Lin":  round(r2_score(yr, MultipleLinearRegression().fit(Xr, yr).predict(Xr)), 3),
        "Poly (d=2)": round(r2_score(yp, PolynomialRegression(2).fit(x1, yp).predict(x1)), 3),
        "Ridge":      round(r2_score(yr, RidgeRegression(1.0).fit(Xr, yr).predict(Xr)), 3),
        "Lasso":      round(r2_score(yr, LassoRegression(0.05).fit(Xr, yr).predict(Xr)), 3),
        "ElasticNet": round(r2_score(yr, ElasticNet(0.05, 0.5).fit(Xr, yr).predict(Xr)), 3),
    }

    # 2) Classification synthetic data (binary separable + mild noise)
    Xc = np.vstack([rng.normal([-1.3, -1.1], 0.9, (60, 2)), rng.normal([1.3, 1.1], 0.9, (60, 2))])
    yc = np.array([0] * 60 + [1] * 60)
    clf_scores = {
        "Logistic":    round(float(np.mean(LogisticRegression().fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
        "KNN (k=5)":   round(float(np.mean(KNNClassifier(5).fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
        "Gaussian NB": round(float(np.mean(GaussianNB().fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
        "Dec. Tree":   round(float(np.mean(DecisionTree(4).fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
        "Rand Forest": round(float(np.mean(RandomForest(9, 4).fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
        "Perceptron":  round(float(np.mean(Perceptron().fit(Xc, yc).predict(Xc) == yc)) * 100, 1),
    }

    # 3) Clustering synthetic blobs
    Xb = np.vstack([rng.normal([-3, -2], 0.5, (40, 2)), rng.normal([3, -1], 0.5, (40, 2)), rng.normal([0, 3], 0.5, (40, 2))])
    km = KMeans(3).fit_predict(Xb)
    kmpp = KMeansPlusPlus(3).fit_predict(Xb)
    db = DBSCAN(0.9, 4).fit_predict(Xb)

    # 4) MLP (XOR) + Adam demo + Optimizers
    Xx = np.array([[0,0],[0,1],[1,0],[1,1]], float)
    yx = np.array([0,1,1,0])
    mlp = MLPBackprop(2, n_hidden=8, lr=0.8, epochs=600).fit(Xx, yx)
    mlp_acc = float(np.mean(mlp.predict(Xx) == yx)) * 100

    # Adam on f(w) = sum((w - 2)^2)
    adam, w_adam, adam_hist = Adam(lr=0.2), np.zeros(2), []
    for _ in range(40):
        adam_hist.append(float(np.sum((w_adam - 2.0) ** 2)))
        w_adam = adam.step(w_adam, 2.0 * (w_adam - 2.0))

    _, bgd_hist = batch_gradient_descent(Xr, yr, lr=0.08, steps=60)
    _, sgd_hist = stochastic_gradient_descent(Xr, yr, lr=0.02, epochs=25)
    _, nwt_hist = newtons_logistic(np.column_stack([np.ones(len(Xc)), Xc]), yc, steps=8)

    out = {
        "regression_r2": reg_scores,
        "classification_acc": clf_scores,
        "clustering": {
            "kmeans_clusters": int(len(set(km))),
            "kmeanspp_clusters": int(len(set(kmpp))),
            "dbscan_clusters": int(len([c for c in set(db) if c >= 0])),
            "dbscan_noise": int(np.sum(db == -1)),
        },
        "mlp_xor_acc": mlp_acc,
        "mlp_losses": mlp.losses_[::20],
        "bgd_losses": bgd_hist[:25],
        "sgd_losses": sgd_hist[:25],
        "adam_losses": adam_hist[:25],
        "newton_final_loss": round(nwt_hist[-1], 4),
    }
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    main()
