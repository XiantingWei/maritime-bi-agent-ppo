"""Check the reported summary statistics from the archived CSV files."""
import csv
from pathlib import Path
from statistics import mean, stdev

DATA = Path(__file__).resolve().parent / "data"


def rows(name):
    with (DATA / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


test = rows("mc_test.csv")
assert len(test) == 300
results = {}
for method in ("PPO", "BA-SPO"):
    means = []
    for seed in range(3):
        sample = [r for r in test if r["method"] == method and int(r["seed"]) == seed]
        assert len(sample) == len({r["episode"] for r in sample}) == 50
        means.append(mean(float(r["asc"]) for r in sample))
    results[method] = mean(means)
    print(f"{method}: {mean(means):.4f} +/- {stdev(means):.4f} bit/s/Hz")
gain = 100 * (results["BA-SPO"] / results["PPO"] - 1)
print(f"Relative gain under MC: {gain:.2f}%")
assert round(gain, 2) == 4.49
for label, expected in (("GAE", 6.9315), ("GAE-shared", 6.9042), ("MC", 6.1920)):
    values = [float(r["asc"]) for r in rows("configurations.csv") if r["configuration"] == label]
    assert len(values) == 3 and round(mean(values), 4) == expected
    print(f"{label}: {mean(values):.4f} +/- {stdev(values):.4f}")
print("Checks passed.")
