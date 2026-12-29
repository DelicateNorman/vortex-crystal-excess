"""Interval bounds for two strict local minima with different energies."""

import json
import sys
import numpy as np
from flint import arb, arb_mat, ctx

ctx.prec = 180
one = arb(1)
sizes = [12, 24, 30, 48, 80, 100, 160, 200]


def data(x):
    n = len(x) // 2
    J = arb_mat([[w] for u, v in zip(x[::2], x[1::2]) for w in (-v, u)])
    norm = (J.transpose() * J)[0, 0]
    H = (J * J.transpose()) / norm
    g = x[:]
    E = norm / 2
    for i in range(2 * n):
        H[i, i] += 1
    for i in range(0, 2 * n, 2):
        for j in range(0, i, 2):
            a = x[i] - x[j]
            b = x[i + 1] - x[j + 1]
            r = a * a + b * b
            if not r > 1:
                raise ValueError("spacing")
            E -= r.log() / 2
            for t, d in enumerate([a, b]):
                g[i + t] -= d / r
                g[j + t] += d / r
            xx = (a * a - b * b) / (r * r)
            xy = 2 * a * b / (r * r)
            for k, ell, s in [(i, i, 1), (j, j, 1), (i, j, -1), (j, i, -1)]:
                H[k, ell] += s * xx
                H[k + 1, ell + 1] -= s * xx
                H[k, ell + 1] += s * xy
                H[k + 1, ell] += s * xy
    return E, g, H


def floor_hessian(H):
    shift = one / 10**6
    d = H.nrows()
    for i in range(d):
        H[i, i] -= shift
    trial = np.array([float(a) for a in H.entries()]).reshape(d, d)
    try:
        L = np.linalg.cholesky(trial)
    except np.linalg.LinAlgError as e:
        raise ValueError("curvature") from e
    if not np.isfinite(L).all():
        raise ValueError("factor")
    T = arb_mat(L.tolist())
    # No reliance on the quality of the double-precision factorization.
    res = H - T * T.transpose()
    if not all(abs(e) < shift / (2 * d) for e in res.entries()):
        raise ValueError("inaccurate factor")


def energy(row, n):
    if (
        not isinstance(row, list)
        or len(row) != 2 * n
        or any(type(v) is not int for v in row)
    ):
        raise ValueError("coordinate format")
    x = [arb(v) / 10**36 for v in row]
    E, g, H = data(x)
    if not sum(t * t for t in g) < one / 10**46:
        raise ValueError("force")
    floor_hessian(H)
    return E + arb(0, one / 10**34)


def check(row, n):
    if n != row["n"] or n not in sizes:
        raise ValueError("size")
    lo, hi = row["lo"], row["hi"]
    if type(lo) is not int or type(hi) is not int or not 0 < lo < hi:
        raise ValueError("interval")
    low, high = [energy(row[k], n) for k in ("low", "high")]
    gap = 10**6 * (high - low) / n
    if not lo < gap or not gap < hi:
        raise ValueError("gap")
    return gap


def verify(rows):
    if len(rows) != len(sizes):
        raise ValueError("case list")
    for r, n in zip(rows, sizes):
        print(n, "gap per vortex * 10^6 =", check(r, n).str(14))


if __name__ == "__main__":
    with open(sys.argv[1] if len(sys.argv) > 1 else "pairs.json") as f:
        verify(json.load(f))
