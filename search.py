"""Find low and high local minima. No result of this script is a proof."""

import numpy as np
from scipy.optimize import minimize
import json


def calc(x):
    z = x.view(np.complex128)
    t = z[:, None] - z
    np.fill_diagonal(t, 1)
    f = 0.5 * np.vdot(x, x) - 0.5 * np.sum(np.log(np.abs(t)))
    v = z - (np.sum(1 / t, axis=1) - 1).conj()
    return f, v.view(float)


def hess(z):
    t = z[:, None] - z
    np.fill_diagonal(t, 1)
    m = -1 / t**2
    np.fill_diagonal(m, 0)
    m[np.diag_indices(len(z))] = -m.sum(1)
    u = 1j * z
    u = u.view(float) / np.linalg.norm(z)
    H = np.eye(len(u)) + np.outer(u, u)
    H[::2, ::2] += m.real
    H[1::2, 1::2] -= m.real
    H[::2, 1::2] -= m.imag
    H[1::2, ::2] -= m.imag
    return H


def run(n, count):
    rng = np.random.default_rng(2601 + n)
    found = []
    for j in range(count):
        z = np.sqrt(n * rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
        res = minimize(
            calc,
            z.view(float),
            jac=True,
            method="L-BFGS-B",
            options=dict(maxiter=1800, gtol=1e-11, ftol=1e-15, maxcor=25),
        )
        x = res.x
        for _ in range(4):
            h = hess(x.view(complex))
            x -= np.linalg.solve(h, calc(x)[1])
        f, grad = calc(x)
        lam = np.linalg.eigvalsh(hess(x.view(complex)))[0]
        if lam > 1e-8 and np.linalg.norm(grad) < 1e-9:
            found.append((float(f), float(lam), x.tolist()))
    found.sort()
    if not found:
        return
    print(
        n,
        len(found),
        len(set(round(i[0], 8) for i in found)),
        found[0][:2],
        found[-1][:2],
        (found[-1][0] - found[0][0]) / n,
    )
    with open("raw" + str(n) + ".json", "w") as out:
        json.dump([found[0], found[-1]], out)


if __name__ == "__main__":
    for n in (12, 16, 24, 30, 36, 48, 64, 80, 100, 128, 160, 200):
        run(n, 48 if n <= 100 else 24)
