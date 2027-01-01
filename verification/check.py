"""Finite checks for Quantum Outlier Memory. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

import math
import itertools
import numpy as np
for n in range(3, 11):
    J = np.ones((n, n)) / n
    V = (np.eye(n) - J) * math.sqrt(n / (n - 1))
    for m in range(1, n):
        scale = (n - 1) / m / math.comb(n, m + 1)
        Q = np.zeros_like(V)
        for S in itertools.combinations(range(n), m + 1):
            u = np.zeros(n)
            u[list(S)] = 1
            K = np.diag(u) - np.outer(u, u) / (m + 1)
            Q += scale * K
            assert np.max(abs(np.sum(np.square(K @ V), axis=0) - u * n * m / (m + 1) / (n - 1))) < 1e-10
        assert np.allclose(Q, np.eye(n) - J)
        G = ((m + 1) * np.eye(m + 1) - 1) / m
        for t in range(2, 9):
            G = G * ((n * np.eye(m + 1) - 1) / (n - 1))
            d = np.linalg.eigvalsh(G)[0]
            G = G - d * np.eye(m + 1)
            r = (1 / m if t % 2 == 0 else 1) / (n - 1) ** (t - 1)
            assert np.allclose(np.diag(G), r)
            assert np.linalg.matrix_rank(G, tol=1e-10) == (1 if t % 2 == 0 else m)
        for k in range(1, 8):
            f = sum((math.comb(k, t) * (n - 1) ** t * (1 if t == 0 else (1 / m if t % 2 == 0 else 1) / (n - 1) ** (t - 1)) for t in range(k + 1))) / n ** k
            assert abs(f - (1 + 2 ** (k - 1) * (n - 1) + (2 ** (k - 1) - 1) * (n - 1) / m) / n ** k) < 1e-10
            if m == n - 1:
                assert abs(f - (2 / n) ** (k - 1)) < 1e-10
print('All subset instruments, residual Gram ranks and orthogonal-shot formulae verified from n=3 to 10.')

# The one-excitation multiplicity projector can also be obtained from
# the singular vectors of collective excitation removal in the full qubit space.
for n in range(2,9):
    low=np.zeros((2**n,n))
    labels=[1<<j for j in range(n)]
    for k,x in enumerate(labels):
        for j in range(n):
            if x & (1<<j):
                low[x^(1<<j),k]+=1
    zero=np.eye(n)-np.linalg.pinv(low)@low
    assert np.allclose(np.diag(zero),(n-1)/n)
    simplex=n*zero/(n-1)
    for t in range(1,6):
        gram=simplex**t
        unrestricted=1-np.linalg.eigvalsh(gram)[0]
        assert abs(unrestricted-(n-1)**(1-t-(t%2==0)))<1e-11
print("Direct spin-sector projections and joint-receiver failure spectra agree for n from 2 to 8.")
