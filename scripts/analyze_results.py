import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

results_dir = Path("results/processed")
figures_dir = Path("results/figures")

figures_dir.mkdir(parents=True, exist_ok=True)

files = {
    "CPU": "cpu_results.csv",
    "Memory": "memory_results.csv",
    "Disk": "disk_results.csv",
    "Network": "network_results.csv",
}

for name, filename in files.items():
    path = results_dir / filename

    if not path.exists():
        print(f"{filename} not found. Skipping {name}.")
        continue

    df = pd.read_csv(path)
    print(f"\n{name} Results:")
    print(df.head())

print("\nAnalysis complete.")
