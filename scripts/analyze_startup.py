import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/processed/startup_results.csv")

print(df)

summary = df.groupby("environment")["startup_time_ms"].mean()

print("\nAverage Startup Time:")
print(summary)

summary.plot(
    kind="bar",
    title="Container and VM Startup Time"
)

plt.ylabel("Startup Time (ms)")
plt.xlabel("Environment")
plt.tight_layout()

plt.savefig("results/figures/startup_comparison.png", dpi=300)

plt.show()
