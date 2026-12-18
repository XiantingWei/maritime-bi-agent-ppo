"""Render the README figure from data/ using Matplotlib."""
from pathlib import Path
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from statistics import mean
root = Path(__file__).resolve().parent
def load(name):
    with (root / "data" / name).open(encoding="utf8") as file:
        return list(csv.DictReader(file))
plt.rcParams.update({"font.size": 11, "text.color":"#18324c", "axes.labelcolor":"#18324c",
                     "axes.spines.right":False,"axes.spines.top":False, "axes.edgecolor":"#bbc9d5"})
fig, axes = plt.subplots(1, 2, figsize=(11, 3.9), layout="constrained")
for ax in axes:
    ax.grid(axis="y",color="#e5ebef")
    ax.set_axisbelow(True)
rows = load("mc_test.csv")
groups = ["PPO","BA-SPO"]
colors = ["#187f82","#2a5092","#bc581d"]
for idx,color in enumerate(colors):
    values = [mean(float(r["asc"]) for r in rows if int(r["seed"])==idx and r["method"]==m) for m in groups]
    axes[0].plot(groups, values, marker="o", color=color, lw=2, label=f"Seed {idx}")
axes[0].legend(frameon=False,loc="upper left")
axes[0].set_title("Matched MC test · ASC (bit/s/Hz)",loc="left",weight="bold")
axes[0].set_xlim(-.3,1.3)
axes[0].set_xlabel("Policy")
configs = load("configurations.csv")
for idx,color in enumerate(colors):
    labels = ["MC","GAE","GAE-shared"]
    vals = [next(float(r["asc"]) for r in configs if r["configuration"]==l and int(r["seed"])==idx) for l in labels]
    axes[1].scatter([i+(idx-1)*.06 for i in range(3)],vals,color=color,s=46)
axes[1].set_xticks(range(3),labels)
axes[1].set_xlim(-.45,2.45)
axes[1].set_title("BA-SPO configurations · ASC (bit/s/Hz)",loc="left",weight="bold")
axes[1].set_xlabel("Training configuration")
fig.savefig(root / "results.png", dpi=165)
