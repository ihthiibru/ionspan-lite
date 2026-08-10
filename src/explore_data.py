print("SCRIPT STARTED")
import pandas as pd

df = pd.read_csv("data/trips.csv")

print("Shape (rows, columns):", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn info & data types:")
print(df.info())

print("\nSummary statistics:")
print(df.describe())

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(df["distance_km"], df["battery_used_pct"], alpha=0.5)
plt.xlabel("Distance (km)")
plt.ylabel("Battery Used (%)")
plt.title("Distance vs Battery Usage")
plt.savefig("data/distance_vs_battery.png")
print("\nPlot saved to data/distance_vs_battery.png")