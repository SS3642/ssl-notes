CELLS = [
("md", r"""
# Matplotlib Basics

**SSL Handbook companion notebook 03** · Compiled by Sanidhya Saraf

Everything from the Matplotlib pages of my notes, runnable. `plt.xxx` draws on the current figure; `plt.show()` displays it.
"""),
("code", r"""
import numpy as np
import matplotlib.pyplot as plt
x = np.linspace(0, 10, 40); y = np.sin(x)
"""),
("md", r"""
## 1. Line plots, markers and format strings

| Short form `"r*:"` | colour `r`, marker `*`, line style `:` |
|---|---|
| colours | `r g b k m c y w`, names like `"hotpink"`, hex |
| markers | `o * . x + s D ^ v` |
| line styles | `-` solid, `--` dashed, `:` dotted, `-.` dash-dot |
"""),
("code", r"""
plt.figure(figsize=(10, 4))
plt.plot(x, y, marker="o", label="marker='o'")
plt.plot(x, y + 1.5, "r*:", label="'r*:'")
plt.plot(x, y + 3, marker="o", ms=8, mec="g", mfc="hotpink", ls="-.", label="ms, mec, mfc, ls")
plt.legend(); plt.show()
"""),
("code", r"""
plt.plot(np.array([3, 8, 1, 10]), "bo-")      # only y given: x is 0, 1, 2, 3
plt.show()
"""),
("md", r"""
## 2. Titles, labels, grid, legend, limits
"""),
("code", r"""
pulse = np.array([80, 85, 90, 95, 100, 105, 110, 115, 120, 125])
cal = np.array([240, 250, 260, 270, 280, 290, 300, 310, 320, 330])
font1 = {"family": "serif", "color": "blue", "size": 14}
font2 = {"family": "serif", "color": "darkred", "size": 11}
plt.title("Sports Watch Data", fontdict=font1, loc="left")
plt.xlabel("Average Pulse", fontdict=font2); plt.ylabel("Calorie Burnage", fontdict=font2)
plt.plot(pulse, cal, label="Calorie vs Pulse")
plt.grid(axis="y"); plt.legend(loc="upper left"); plt.xlim(75, 130); plt.ylim(230, 340)
plt.show()
"""),
("md", r"""
## 3. Subplots
"""),
("code", r"""
plt.figure(figsize=(9, 3))
plt.subplot(1, 2, 1); plt.plot(x, np.sin(x)); plt.title("sin")
plt.subplot(1, 2, 2); plt.plot(x, np.cos(x), "g"); plt.title("cos")
plt.suptitle("plt.subplot(rows, cols, index)"); plt.tight_layout(); plt.show()
"""),
("code", r"""
fig, axes = plt.subplots(2, 2, figsize=(8, 5))      # object-oriented style: one Axes per panel
axes[0, 0].plot(x, y); axes[0, 0].set_title("line")
axes[0, 1].scatter(x, y, s=10); axes[0, 1].set_title("scatter")
axes[1, 0].bar(["A", "B", "C"], [3, 8, 1]); axes[1, 0].set_title("bar")
axes[1, 1].hist(np.random.default_rng(0).normal(size=500), bins=20); axes[1, 1].set_title("hist")
fig.tight_layout(); plt.show()
"""),
("md", r"""
## 4. Scatter with colour map, bar, histogram, pie
"""),
("code", r"""
rng = np.random.default_rng(1)
xs, ys = rng.integers(100, size=100), rng.integers(100, size=100)
colors, sizes = rng.integers(100, size=100), rng.integers(10, 300, size=100)
plt.scatter(xs, ys, c=colors, s=sizes, alpha=0.6, cmap="nipy_spectral")
plt.colorbar()          # which colour corresponds to which value
plt.show()
"""),
("code", r"""
plt.figure(figsize=(10, 3))
plt.subplot(1, 3, 1); plt.bar(np.array(["A", "B", "C", "D"]), np.array([3, 8, 1, 10]), color="r", width=0.5)
plt.subplot(1, 3, 2); plt.hist(rng.normal(size=1000), bins=30, edgecolor="black")
plt.subplot(1, 3, 3); plt.pie(np.array([35, 25, 25, 15]), labels=["Apples", "Bananas", "Cherries", "Dates"])
plt.tight_layout(); plt.show()
"""),
("md", r"""
## 5. Saving

Call `savefig` **before** `show` (show clears the figure).
"""),
("code", r"""
plt.plot(x, y); plt.savefig("sine.png", dpi=150, bbox_inches="tight"); plt.close()
import os; print(os.path.exists("sine.png")); os.remove("sine.png")
"""),
]
