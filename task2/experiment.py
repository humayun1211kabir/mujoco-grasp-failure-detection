import numpy as np
import pandas as pd
from pathlib import Path
from grasp import run_trial

rng = np.random.default_rng(42)

rows = []

for i in range(20):

    if i < 10:
        x, y = rng.uniform(-.01, .01, 2)
        group = "near-centre"
    else:
        x = rng.choice([-1, 1]) * rng.uniform(.06, .09)
        y = rng.uniform(-.01, .01)
        group = "off-centre"

    row = run_trial(float(x), float(y))
    row["trial"] = i + 1
    row["group"] = group

    rows.append(row)

    print(f"Trial {i + 1}: Success = {row['success']}")

df = pd.DataFrame(rows)

columns = [
    "trial", "group", "x", "y",
    "initial_z", "final_z", "min_hold_z",
    "closing_left", "closing_right",
    "left_contact", "right_contact", "success"
]

df = df[columns]

results_dir = Path(__file__).resolve().parent.parent / "results"

results_dir.mkdir(exist_ok=True)

df.to_csv(results_dir / "grasp_trials.csv", index=False)

print("\nTotal trials:", len(df))
print("Successful trials:", df["success"].sum())
print("Failed trials:", (~df["success"]).sum())
print("Success rate (%):", 100 * df["success"].mean())

print("\nSuccess rate by group (%):")
print(df.groupby("group")["success"].mean() * 100)

print("\nCSV saved:", results_dir / "grasp_trials.csv")