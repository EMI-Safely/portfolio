# Machine Learning Exercises

**Status:** Ongoing  |  **Date:** December 2026  |  **Type:** personal project

## Summary

Basic models implemented from scratch in plain Python and NumPy (**zero `scikit-learn`**, **raw `.py` files only — no notebooks**), with structured `TODO` folders for heavier algorithms to add later.

## Tools

Python, NumPy

## Key results

Implemented and smoke-tested **20 lightweight models** across regression, classification, clustering, CPU neural networks, and optimization via `run_all.py` (with **14 empty `TODO` folders** queued for future study). Verified XOR convergence on the manual-backprop MLP (**100%**), strong linear/regularized fits (Multi-Linear **R²=0.96**, Ridge **R²=0.96**), and clean classifier accuracy (**97.5%** KNN, **100.0%** Random Forest).

![preview](images/preview.png)

## Files

- `from_scratch/regression/` : 7 regression models (Simple Linear, Multiple Linear, Polynomial, Ridge, Lasso, Elastic Net, Logistic)
- `from_scratch/classification/` : 4 classifiers (KNN, Gaussian NB, Decision Tree, Random Forest) + `*_todo/` stubs
- `from_scratch/clustering/` : 3 clusterers (K-Means, K-Means++, DBSCAN) + `hierarchical_todo/`
- `from_scratch/neural_networks/` : 3 CPU prototypes (Perceptron, MLP + Backprop, Adam) + `*_todo/` stubs
- `from_scratch/optimization/` : 3 optimizers (Batch GD, SGD, Newton's Method) + `*_todo/` stubs
- `run_all.py` : single-command smoke test verifying all 20 implementations
- `images/preview.png` : summary benchmark chart

## Progress

**Regression (Done — 7/7)**
- [x] Simple linear regression (`simple_linear.py`)
- [x] Multiple linear regression (`multiple_linear.py`)
- [x] Polynomial regression (`polynomial.py`)
- [x] Ridge regression (`ridge.py`)
- [x] Lasso regression (`lasso.py`)
- [x] Elastic Net regression (`elastic_net.py`)
- [x] Logistic regression (`logistic.py`)

**Classification (4 Done / 4 TODO)**
- [x] KNN (`knn.py`)
- [x] Gaussian Naive Bayes (`naive_bayes.py`)
- [x] Decision Tree (`decision_tree.py`)
- [x] Random Forest (`random_forest.py`)
- [ ] SVM (`svm_todo/`)
- [ ] Gradient Boosting (`gradient_boosting_todo/`)
- [ ] AdaBoost (`adaboost_todo/`)
- [ ] XGBoost (`xgboost_todo/`)

**Clustering & Dimensionality Reduction (3 Done / 2 TODO)**
- [x] K-Means (`kmeans.py`)
- [x] K-Means++ (`kmeans_plus_plus.py`)
- [x] DBSCAN (`dbscan.py`)
- [ ] Hierarchical Clustering (`hierarchical_todo/`)
- [ ] Dimensionality Reduction (`dimensionality_reduction_todo/`)

**Neural Networks — CPU Prototypes (3 Done / 6 TODO)**
- [x] Perceptron (`perceptron.py`)
- [x] MLP + Backpropagation (`mlp_backprop.py`)
- [x] Adam optimizer (`adam.py`)
- [ ] Momentum (`momentum_todo/`)
- [ ] RMSProp (`rmsprop_todo/`)
- [ ] CNN (`cnn_todo/`)
- [ ] RNN (`rnn_todo/`)
- [ ] GRU (`gru_todo/`)
- [ ] Transformer (`transformer_todo/`)

**Optimization Algorithms (3 Done / 2 TODO)**
- [x] Batch Gradient Descent (`batch_gd.py`)
- [x] Stochastic Gradient Descent (`sgd.py`)
- [x] Newton's Method (`newtons_method.py`)
- [ ] Coordinate Descent (`coordinate_descent_todo/`)
- [ ] Genetic Algorithms (`genetic_algorithms_todo/`)

## Run it

```bash
pip install numpy matplotlib
python run_all.py
```

## Learning log & notes

- Starting from closed-form OLS (`lstsq` / `solve`) made Ridge (`alpha * I` with `I[0,0]=0` to leave the intercept unpenalized) click immediately.
- Lasso and Elastic Net use subgradient updates (`np.sign(w)`) because L1 isn't differentiable at zero — simple and transparent to read.
- Implementing K-Means++ seeding (`d^2`-weighted sampling) showed why random initialization in plain K-Means gets trapped more often.
- Coding XOR backpropagation in 25 lines of NumPy (`do -> dW2 -> dh -> dW1`) finally demystified what deep-learning frameworks automate.

## Assumptions and limitations

- Raw `.py` modules only — no Jupyter notebooks and **no `scikit-learn`** used inside the implementations.
- Smoke tests in `run_all.py` use minimal synthetic NumPy data generated inline solely to verify shapes, convergence, and sanity metrics.
- Heavier models (`SVM`, `CNN`, `RNN/GRU/Transformer`, `Hierarchical`, boosting trees, etc.) are intentionally stubbed as empty `*_todo/` folders to finish incrementally.

## What I learned

What ML libraries actually do under the hood: matrix solves, penalty terms, Gini splits, density queues, chain-rule gradients, and adaptive step scaling — all readable in plain NumPy before ever touching a framework.
