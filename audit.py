"""Cross-check by complex singular values and the equilibrium virial identity."""

import json
import numpy as np
from scipy.spatial.distance import pdist


def audit(x):
    z = np.array(x, dtype=float).view(complex) / 1e36
    n = len(z)
    d = z[:, None] - z[None, :]
    np.fill_diagonal(d, np.inf)
    W = 1 / d
    assert np.linalg.norm(W.sum(axis=1) - z.conj()) < 2e-12
    M = -(W * W)
    np.fill_diagonal(M, -M.sum(1))
    s = np.linalg.svd(M, compute_uv=False)
    assert abs(s[0] - 1) < 1e-11 and s[1] < 1 - 1e-6
    # Use the product over all distances in extended precision through the log.
    logs = np.log(pdist(np.stack((z.real, z.imag), axis=1)).astype(np.longdouble))
    val = n * (n - 1) / 4 - logs.sum()
    return val, 1 - s[1]


with open("pairs.json") as f:
    for row in json.load(f):
        n = row["n"]
        (E, a), (F, b) = [audit(row[k]) for k in ("low", "high")]
        diff = (F - E) * 10**6 / n
        if not row["lo"] < diff < row["hi"]:
            raise ValueError
        print(n, round(float(diff), 7), "smaller curvature", round(float(min(a, b)), 9))
