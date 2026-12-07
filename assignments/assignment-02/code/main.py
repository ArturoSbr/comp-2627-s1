import numpy as np


def p_hat(X, beta):
    z = X @ beta
    probs = 1.0 / (1.0 + np.exp(-z))
    return np.clip(probs, 1e-15, 1 - 1e-15)


def nabla(X, y, probs):
    n = len(y)
    gradient = (X.T @ (probs - y)) / n
    return gradient


def update(beta, gradient, alpha):
    beta_new = beta - alpha * gradient
    return beta_new


def logistic_regression(X, y, alpha=0.5, tol=1e-6, max_iter=20_000):
    beta = np.zeros(X.shape[1])

    for _ in range(max_iter):
        probs = p_hat(X, beta)
        gradient = nabla(X, y, probs)
        beta = update(beta, gradient, alpha)

        if np.linalg.norm(gradient) < tol:
            break

    return beta
