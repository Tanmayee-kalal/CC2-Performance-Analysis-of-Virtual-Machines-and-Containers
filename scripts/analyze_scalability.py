import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("results/processed/scalability_results.csv")

print(df)

summary = df.groupby("environment")["throughput"].mean()

print("\nAverage Scalability Performance:")
print(summary)

summary.plot(
    kind="bar",
    title="Scalability Comparison"
)

plt.ylabel("Throughput")
plt.xlabel("Environment")
plt.tight_layout()

plt.savefig("results/figures/scalability_comparison.png", dpi=300)

plt.show()
