import numpy as np



# Q1. Compute the linear risk score `z` and pass it through the sigmoid
# function to get predicted probabilities `probs` (see lecture notes;
# hint: `@` for matrix-vector multiplication and `np.exp()`).
def p_hat(X, beta):
    z = X @ beta
    probs = 1 / (1 + np.exp(-z))
    # Clip probabilities slightly away from 0 and 1 so they do not round to
    # exact 0 or 1 due to float imprecision.
    return np.clip(probs, 1e-15, 1 - 1e-15)


# Q2. Compute the gradient of the average negative log-likelihood J(beta)
# using the matrix formula from the lecture notes (hint: `X.T` and `@`).
def nabla(X, y, probs):
    n = len(y)
    gradient = (1 / n) * (X.T @ (probs - y))
    return gradient


# Q3. Perform one gradient descent update step on `beta` using learning rate
# `alpha` (see lecture notes).
def update(beta, gradient, alpha):
    beta_new = beta - alpha * gradient
    return beta_new


# Q4 & Q5. Put your helper functions (`p_hat`, `nabla`, `update`) together to
# run full-batch gradient descent. The grader checks your loop logic (Q4) and
# convergence on the credit default dataset (Q5).
def logistic_regression(X, y, alpha=0.5, tol=1e-6, max_iter=20_000):
    # Initialize `beta` as a 1D array of zeros of length p
    # (hint: `X.shape[1]` and `np.zeros()`)
    beta = np.zeros(X.shape[1])

    for _ in range(max_iter):
        probs = p_hat(X, beta)
        gradient = nabla(X, y, probs)
        beta = update(beta, gradient, alpha)

        # Stop early when the norm of `gradient` is smaller than `tol`
        # Hint: `np.linalg.norm()` to calculate the norm and compare that
        # against `tol`.
        if np.linalg.norm(gradient) < tol:  # Replace this
            break

    return beta
