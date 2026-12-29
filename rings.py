"""Two-ring diagnostic. Solve on five representatives and test all particles."""

import mpmath as mp

mp.mp.dps = 90


def run(m):
    # k1=2, k2=3. Use coordinates with disk radius sqrt(5m).
    root = mp.expjpi(mp.mpf(2) / m)
    r = mp.sqrt(mp.mpf(2 * m - 1) / 2)
    R = mp.sqrt(mp.mpf(7 * m - 1) / 2)

    def reps(u, v, w, y, t):
        z = R * mp.exp(y + 1j * (2 * mp.pi / (3 * m) + t))
        return [
            r * mp.exp(u),
            r * mp.exp(v + mp.j * mp.pi / m),
            R * mp.exp(w),
            z,
            z.conjugate(),
        ]

    def residual(a):
        return a.conjugate() - mp.fsum(1 / (a - b) for b in sites if b != a)

    def equations(*x):
        z = reps(*x)
        # Each representative is the first member of its orbit.
        F = []
        for a in z[:4]:
            val = a.conjugate() - (m - 1) / (2 * a)
            val -= mp.fsum(m * a ** (m - 1) / (a**m - b**m) for b in z if b != a)
            F.append(a * val)
        return [q.real for q in F] + [F[-1].imag]

    start = [0] * 5
    first = max(abs(x) for x in equations(*start))
    sol = list(mp.findroot(equations, start, tol=mp.mpf("1e-82")))
    sites = [a * root**j for a in reps(*sol) for j in range(m)]
    err = max(abs(residual(a)) for a in sites)
    gap = min(abs(a - b) for j, a in enumerate(sites) for b in sites[:j])
    # Alternate the signs on the first two m-orbits (the inner ring).
    v = [a if j < m else -a if j < 2 * m else 0 for j, a in enumerate(sites)]
    q = mp.fsum(abs(x) ** 2 for x in v)
    curvature = (
        1
        + mp.fsum(
            (((v[j] - v[k]) / (a - b)) ** 2).real
            for j, a in enumerate(sites)
            for k, b in enumerate(sites[:j])
        )
        / q
    )
    print(
        m,
        *(
            mp.nstr(x, 9)
            for x in (first, max(abs(x) for x in sol), err, gap, curvature)
        ),
    )
    assert err < mp.mpf("1e-72") and curvature < 0


if __name__ == "__main__":
    for m in (8, 12, 16, 24, 32):
        run(m)
