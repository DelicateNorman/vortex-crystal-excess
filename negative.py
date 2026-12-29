"""Adversarial controls, including an actual unstable relative equilibrium."""

import json
from flint import arb
from verify import check

with open("pairs.json") as f:
    r = json.load(f)[0]
x = r["high"]
y = x[:]
y[1] += 10**16
ring = []
for k in range(12):
    t = arb.pi() * k / 6
    for v in (t.cos(), t.sin()):
        ring.append(
            int(((arb(11) / 2).sqrt() * 10**36 * v).mid().floor().unique_fmpz())
        )
bad = [
    (dict(r, high=ring), "curvature"),
    (dict(r, high=y), "force"),
    (dict(r, low=x), "gap"),
    (dict(r, low=x, high=r["low"]), "gap"),
    (dict(r, low=x[2:] + x[2:4]), "spacing"),
    (dict(r, high=x[:-2]), "coordinate format"),
    (dict(r, high=[float(x[0])] + x[1:]), "coordinate format"),
    (dict(r, lo=r["lo"] - 2, hi=r["lo"]), "gap"),
    (dict(r, n=24), "size"),
    (dict(r, lo=0), "interval"),
]
for j, (t, msg) in enumerate(bad):
    try:
        check(t, 12)
    except ValueError as err:
        if str(err) != msg:
            raise
        print(j, msg, "rejected")
        continue
    raise ArithmeticError("invalid pair accepted")
