"""Plot the certified centers in units of the common trap radius."""

import json
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

with open("pairs.json") as f:
    rows = {r["n"]: r for r in json.load(f)}
plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
fig, grid = plt.subplots(2, 2, figsize=(8.1, 8.5))
fig.subplots_adjust(
    left=0.03, right=0.97, bottom=0.02, top=0.9, hspace=0.17, wspace=0.03
)
for j, (key, col, label) in enumerate(
    [("low", "#155E75", "Lower energy"), ("high", "#AE441B", "Higher energy")]
):
    grid[0, j].set_title(label, fontsize=15, color=col, pad=12, fontweight="bold")
    for axis, n in zip(grid[:, j], [30, 200]):
        z = np.array(rows[n][key], float).view(complex) / 1e36
        z *= np.exp(-1j * np.angle(z[np.argmax(abs(z))])) / np.sqrt(n)
        axis.set(aspect="equal", xlim=(-1.07, 1.07), ylim=(-1.07, 1.07))
        axis.add_patch(Circle((0, 0), 1, fc="#F5F7F9", ec="#8394A2", lw=1.15, ls="--"))
        axis.scatter(z.real, z.imag, s=64 if n < 100 else 19, c=col, ec="none")
        axis.axis("off")
        axis.text(
            0.02,
            0.94,
            "N = " + str(n),
            transform=axis.transAxes,
            color="#26323D",
            fontsize=11,
        )
fig.savefig("crystals.pdf", bbox_inches="tight")
fig.savefig("preview.png", bbox_inches="tight", dpi=92)
