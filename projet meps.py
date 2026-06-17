import numpy as np

L = 4
lam = 1.0
mu1 = 1.0
mu2 = 2.0

mu = 1 / (1/mu1 + 1/mu2)

Q = np.zeros((L+1, L+1))

for i in range(L+1):
    if i < L:
        Q[i, i+1] = lam
    if i > 0:
        Q[i, i-1] = mu
    Q[i, i] = -np.sum(Q[i])

A = Q.T
A[-1] = np.ones(L+1)
b = np.zeros(L+1)
b[-1] = 1

pi_markov = np.linalg.solve(A, b)

print("Distribution stationnaire (Markov) :", pi_markov)

rho = lam / mu
Z = sum(rho**n for n in range(L+1))
pi_petri = [rho**n / Z for n in range(L+1)]

print("Distribution stationnaire (RdPS) :", pi_petri)

