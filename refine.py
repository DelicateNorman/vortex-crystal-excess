"""Turn selected search output into rational proposals. Run verify.py separately."""

from verify import arb, arb_mat, sizes, data
import json


def refine(raw):
    x = [arb(v) for v in raw]
    for _ in range(2):
        E, g, H = data(x)
        correction = H.solve(arb_mat([[v] for v in g]))
        x = [(v - t).mid() for v, t in zip(x, correction.entries())]
    return [int((v * 10**36).mid().floor().unique_fmpz()) for v in x]


def run(n):
    with open("raw" + str(n) + ".json") as f:
        low, high = json.load(f)
    x, y = refine(low[2]), refine(high[2])
    k = int((high[0] - low[0]) * 1e6 / n)
    print(n, k, k + 1)
    return dict(n=n, lo=k, hi=k + 1, low=x, high=y)


if __name__ == "__main__":
    rows = [run(n) for n in sizes]
    with open("pairs.json", "w") as f:
        json.dump(rows, f, indent=1)
        f.write("\n")
