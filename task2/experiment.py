
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

from grasp import run_trial

os.makedirs("../results", exist_ok=True)

rng = np.random.default_rng(42)

rows = []
sample_data = []

print("Running 20 grasp trials...")

for i in range(20):

    if i < 10:
        x, y = rng.uniform(-0.01, 0.01, 2)
        group = "Near-centre"
    else:
        x = rng.choice([-1, 1]) * rng.uniform(0.06, 0.09)
        y = rng.uniform(-0.01, 0.01)
        group = "Off-centre"

    result = run_trial(float(x), float(y))

    samples = result.pop("samples")

    result["trial"] = i + 1
    result["group"] = group

    rows.append(result)

    for j, height in enumerate(samples):
        sample_data.append({
            "trial": i + 1,
            "time": j * 0.002,
            "height": height
        })

    print("Trial", i + 1, "Success:", result["success"])


# Save CSV
df = pd.DataFrame(rows)
df.to_csv("../results/grasp_trials.csv", index=False)

samples_df = pd.DataFrame(sample_data)
samples_df.to_csv("../results/height_samples.csv", index=False)


# Calculate success rate
near_rate = 100 * df[df["group"] == "Near-centre"]["success"].mean()
off_rate = 100 * df[df["group"] == "Off-centre"]["success"].mean()

print("\nNear-centre success rate:", near_rate, "%")
print("Off-centre success rate:", off_rate, "%")


# Graph 1: Successful and failed grasp
success_trials = df[df["success"] == True]
failed_trials = df[df["success"] == False]

plt.figure(figsize=(9, 5))

for group_df, label in [
    (success_trials, "Successful grasp"),
    (failed_trials, "Failed grasp")
]:
    if len(group_df) > 0:
        trial = int(group_df.iloc[0]["trial"])

        data = samples_df[samples_df["trial"] == trial]

        plt.plot(data["time"], data["height"], label=label)

        threshold = float(
            group_df.iloc[0]["initial_z"]
        ) + 0.05

threshold = df["initial_z"].iloc[0] + 0.05
plt.axhline(threshold, linestyle="--", label="Lift threshold")
plt.xlabel("Time (seconds)")
plt.ylabel("Cube height (m)")
plt.title("Grasp Height vs Time")
plt.legend()
plt.grid()
plt.savefig("../results/success_height.png")
plt.close()


# Graph 2: Success rate comparison
plt.figure(figsize=(7, 5))

plt.bar(
    ["Near-centre", "Off-centre"],
    [near_rate, off_rate]
)

plt.ylabel("Success rate (%)")
plt.ylim(0, 100)
plt.title("Grasp Success Rate Comparison")
plt.grid(axis="y")

plt.savefig("../results/success_rate.png")
plt.close()


print("\nAll experiments completed!")
print("CSV and graphs saved in results folder.")
