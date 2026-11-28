
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv("dataset/final_water_quality.csv")

# Convert date column
df["DATE"] = pd.to_datetime(df["DATE"])

# Create output folder
os.makedirs("output", exist_ok=True)

# Set visualization style
sns.set_style("whitegrid")

print("\n===================================")
print("WATER QUALITY DATA ANALYSIS")
print("===================================")

print("\nDataset Loaded Successfully!")

print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# ==========================================
# 2. OVERALL STATISTICAL ANALYSIS
# ==========================================

numeric_columns = [
    "PH",
    "TEMPERATURE",
    "TURBIDITY",
    "DISSOLVED_OXYGEN",
    "CONDUCTIVITY",
    "TDS",
    "HARDNESS"
]

print("\n========== OVERALL STATISTICS ==========")

print("\nAverage Values:")
print(df[numeric_columns].mean())

print("\nMinimum Values:")
print(df[numeric_columns].min())

print("\nMaximum Values:")
print(df[numeric_columns].max())

print("\nStandard Deviation:")
print(df[numeric_columns].std())


# ==========================================
# 3. LOCATION-WISE RECORD COUNT
# ==========================================

print("\n========== LOCATION ANALYSIS ==========")

location_count = df["LOCATION"].value_counts()

print("\nRecords Per Location:")
print(location_count)


# ==========================================
# 4. AVERAGE pH BY LOCATION
# ==========================================

avg_ph = df.groupby("LOCATION")["PH"].mean()

print("\nAverage pH by Location:")
print(avg_ph)


# ==========================================
# 5. AVERAGE TURBIDITY BY LOCATION
# ==========================================

avg_turbidity = df.groupby("LOCATION")["TURBIDITY"].mean()

print("\nAverage Turbidity by Location:")
print(avg_turbidity)


# ==========================================
# 6. AVERAGE DISSOLVED OXYGEN BY LOCATION
# ==========================================

avg_oxygen = df.groupby("LOCATION")["DISSOLVED_OXYGEN"].mean()

print("\nAverage Dissolved Oxygen by Location:")
print(avg_oxygen)


# ==========================================
# 7. AVERAGE TEMPERATURE BY LOCATION
# ==========================================

avg_temperature = df.groupby("LOCATION")["TEMPERATURE"].mean()

print("\nAverage Temperature by Location:")
print(avg_temperature)


# ==========================================
# 8. HIGHEST AND LOWEST MEASUREMENTS
# ==========================================

print("\n========== HIGHEST AND LOWEST VALUES ==========")

highest_ph = df.loc[df["PH"].idxmax()]
lowest_ph = df.loc[df["PH"].idxmin()]

highest_turbidity = df.loc[df["TURBIDITY"].idxmax()]
lowest_turbidity = df.loc[df["TURBIDITY"].idxmin()]

highest_oxygen = df.loc[df["DISSOLVED_OXYGEN"].idxmax()]
lowest_oxygen = df.loc[df["DISSOLVED_OXYGEN"].idxmin()]

print("\nHighest pH Record:")
print(highest_ph)

print("\nLowest pH Record:")
print(lowest_ph)

print("\nHighest Turbidity Record:")
print(highest_turbidity)

print("\nLowest Turbidity Record:")
print(lowest_turbidity)

print("\nHighest Dissolved Oxygen Record:")
print(highest_oxygen)

print("\nLowest Dissolved Oxygen Record:")
print(lowest_oxygen)


# ==========================================
# 9. MONTHLY WATER QUALITY ANALYSIS
# ==========================================

df["MONTH"] = df["DATE"].dt.month

df["MONTH_NAME"] = df["DATE"].dt.month_name()

monthly_analysis = df.groupby("MONTH").agg({
    "PH": "mean",
    "TEMPERATURE": "mean",
    "TURBIDITY": "mean",
    "DISSOLVED_OXYGEN": "mean"
})

print("\n========== MONTHLY ANALYSIS ==========")

print(monthly_analysis)


# ==========================================
# 10. CHART 1 - AVERAGE pH BY LOCATION
# ==========================================

plt.figure(figsize=(9, 5))

avg_ph.plot(
    kind="bar",
    color="skyblue"
)

plt.title("Average pH by Location")
plt.xlabel("Location")
plt.ylabel("Average pH")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/average_ph.png")

plt.show()


# ==========================================
# 11. CHART 2 - AVERAGE TURBIDITY
# ==========================================

plt.figure(figsize=(9, 5))

avg_turbidity.plot(
    kind="bar",
    color="orange"
)

plt.title("Average Turbidity by Location")
plt.xlabel("Location")
plt.ylabel("Turbidity (NTU)")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/average_turbidity.png")

plt.show()


# ==========================================
# 12. CHART 3 - DISSOLVED OXYGEN
# ==========================================

plt.figure(figsize=(9, 5))

avg_oxygen.plot(
    kind="bar",
    color="green"
)

plt.title("Average Dissolved Oxygen by Location")
plt.xlabel("Location")
plt.ylabel("Dissolved Oxygen (mg/L)")

plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("output/dissolved_oxygen.png")

plt.show()


# ==========================================
# 13. CHART 4 - TEMPERATURE COMPARISON
# ==========================================

plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="LOCATION",
    y="TEMPERATURE",
    estimator="mean",
    errorbar=None
)

plt.title("Average Water Temperature by Location")
plt.xlabel("Location")
plt.ylabel("Temperature (°C)")

plt.tight_layout()

plt.savefig("output/temperature_comparison.png")

plt.show()


# ==========================================
# 14. CHART 5 - MONTHLY pH TREND
# ==========================================

plt.figure(figsize=(10, 5))

plt.plot(
    monthly_analysis.index,
    monthly_analysis["PH"],
    marker="o",
    linewidth=2
)

plt.title("Monthly Average pH Trend")
plt.xlabel("Month Number")
plt.ylabel("Average pH")

plt.xticks(monthly_analysis.index)
plt.grid(True)

plt.tight_layout()

plt.savefig("output/monthly_ph_trend.png")

plt.show()


# ==========================================
# 15. CHART 6 - CORRELATION HEATMAP
# ==========================================

plt.figure(figsize=(11, 7))

correlation = df[numeric_columns].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Water Quality Parameter Correlation")

plt.tight_layout()

plt.savefig("output/correlation_heatmap.png")

plt.show()


# ==========================================
# 16. CHART 7 - pH DISTRIBUTION
# ==========================================

plt.figure(figsize=(9, 5))

sns.histplot(
    data=df,
    x="PH",
    bins=10,
    kde=True
)

plt.title("Distribution of Water pH Levels")
plt.xlabel("pH")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("output/ph_distribution.png")

plt.show()


# ==========================================
# 17. EXPORT STATISTICAL RESULTS
# ==========================================

location_summary = df.groupby("LOCATION").agg({
    "PH": "mean",
    "TEMPERATURE": "mean",
    "TURBIDITY": "mean",
    "DISSOLVED_OXYGEN": "mean",
    "CONDUCTIVITY": "mean",
    "TDS": "mean",
    "HARDNESS": "mean"
}).round(2)

location_summary.to_csv(
    "output/location_summary.csv"
)

monthly_analysis.to_csv(
    "output/monthly_summary.csv"
)

print("\nStatistical Results Exported Successfully!")


# ==========================================
# 18. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print("Total Records:", len(df))

print("Total Locations:", df["LOCATION"].nunique())

print("Average pH:", round(df["PH"].mean(), 2))

print(
    "Average Temperature:",
    round(df["TEMPERATURE"].mean(), 2)
)

print(
    "Average Turbidity:",
    round(df["TURBIDITY"].mean(), 2)
)

print(
    "Average Dissolved Oxygen:",
    round(df["DISSOLVED_OXYGEN"].mean(), 2)
)

print("\nHighest Average pH Location:")
print(avg_ph.idxmax())

print("\nLowest Average pH Location:")
print(avg_ph.idxmin())

print("\nHighest Average Turbidity Location:")
print(avg_turbidity.idxmax())

print("\nEDA Analysis Completed Successfully!")