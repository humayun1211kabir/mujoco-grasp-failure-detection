import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import grasp

results = Path(__file__).resolve().parent.parent / "results"

df = pd.read_csv(results / "grasp_trials.csv")


# Record height samples from an existing trial
def record_trial(row):
    heights = []
    original_phase = grasp.phase

    def recorded_phase(z, closure, seconds):
        samples = original_phase(z, closure, seconds)
        heights.extend(samples)
        return samples

    grasp.phase = recorded_phase

    try:
        result = grasp.run_trial(float(row["x"]), float(row["y"]))
    finally:
        grasp.phase = original_phase

    assert result["success"] == row["success"]
    assert np.isclose(result["final_z"], row["final_z"])

    return np.array(heights)


# Select one successful and one failed trial
successful = df[df["success"]].iloc[0]
failed = df[~df["success"]].iloc[0]

samples_list = []

# Graph 1: Cube height versus time
fig, ax = plt.subplots(figsize=(9, 5))

for row, label, color in [
    (successful, "Successful grasp", "green"),
    (failed, "Failed grasp", "red")
]:
    heights = record_trial(row)

    time = np.arange(1, len(heights) + 1) * grasp.model.opt.timestep

    threshold = row["initial_z"] + 0.05

    ax.plot(time, heights, label=label, color=color)

    ax.axhline(
        threshold,
        linestyle="--",
        color=color,
        alpha=0.6
    )

    samples_list.append(pd.DataFrame({
        "trial": row["trial"],
        "success": row["success"],
        "time_s": time,
        "height_m": heights,
        "threshold_m": threshold
    }))

ax.axvspan(2.7, 3.1, color="gray", alpha=0.15, label="Hold phase")
ax.set_xlabel("Time (seconds)")
ax.set_ylabel("Cube centre height (metres)")
ax.set_title("Cube Height: Successful vs Failed Grasp")
ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(results / "height_vs_time.png", dpi=300)
plt.close(fig)

# Save recorded height samples
pd.concat(samples_list).to_csv(
    results / "grasp_height_samples.csv", index=False
)


# Graph 2: Success rate by cube position
rates = df.groupby("group")["success"].mean() * 100
rates = rates.reindex(["near-centre", "off-centre"])

fig, ax = plt.subplots(figsize=(7, 5))

bars = ax.bar(
    rates.index,
    rates.values,
    color=["green", "red"],
    width=0.5
)

ax.bar_label(bars, fmt="%.0f%%", padding=4)
ax.set_ylim(0, 110)
ax.set_ylabel("Success rate (%)")
ax.set_xlabel("Cube position")
ax.set_title("Grasp Success Rate by Cube Position")
ax.grid(axis="y", alpha=0.3)

fig.tight_layout()
fig.savefig(results / "success_rate.png", dpi=300)
plt.close(fig)

print("Both graphs generated successfully!")
print("Height samples saved successfully!")
print("Results folder:", results)