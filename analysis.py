
import pandas as pd
import numpy as np
import os

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("dataset/water_quality.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

print("\n========== WATER QUALITY DATASET ==========")
print(df.head())


# ==========================================
# 2. DATASET INFORMATION
# ==========================================

print("\n========== DATASET INFORMATION ==========")

print("\nDataset Info:")
df.info()

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())


# ==========================================
# 3. CHECK MISSING VALUES AND DUPLICATES
# ==========================================

print("\n========== DATA QUALITY CHECK ==========")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())


# ==========================================
# 4. BASIC DATA ANALYSIS
# ==========================================

print("\n========== BASIC ANALYSIS ==========")

print("\nLocation Column:")
print(df["Location"])

print("\npH Column:")
print(df["pH"])

print("\nTotal Records:")
print(len(df))

print("\nUnique Locations:")
print(df["Location"].nunique())

print("\nFirst 10 Records:")
print(df.head(10))


# ==========================================
# 5. NUMPY CALCULATIONS
# ==========================================

print("\n========== NUMPY CALCULATIONS ==========")

print("\nAverage pH:")
print(np.mean(df["pH"]))

print("\nAverage Temperature:")
print(np.mean(df["Temperature"]))

print("\nAverage Turbidity:")
print(np.mean(df["Turbidity"]))


# ==========================================
# 6. MINIMUM AND MAXIMUM VALUES
# ==========================================

print("\n========== MINIMUM AND MAXIMUM ==========")

print("\nMaximum pH:")
print(df["pH"].max())

print("\nMinimum pH:")
print(df["pH"].min())

print("\nMaximum Temperature:")
print(df["Temperature"].max())

print("\nMinimum Temperature:")
print(df["Temperature"].min())

print("\nHighest Dissolved Oxygen:")
print(df["Dissolved_Oxygen"].max())

print("\nLowest TDS:")
print(df["TDS"].min())


# ==========================================
# 7. LOCATION-WISE RECORD COUNT
# ==========================================

print("\n========== LOCATION ANALYSIS ==========")

print("\nRecords Per Location:")
print(df["Location"].value_counts())

print("\nAhmedabad Records:")
print((df["Location"] == "Ahmedabad").sum())

print("\nSurat Records:")
print((df["Location"] == "Surat").sum())


# ==========================================
# 8. AVERAGE VALUES BY LOCATION
# ==========================================

print("\n========== AVERAGE BY LOCATION ==========")

print("\nAverage pH:")
print(df.groupby("Location")["pH"].mean())

print("\nAverage Temperature:")
print(df.groupby("Location")["Temperature"].mean())

print("\nAverage Turbidity:")
print(df.groupby("Location")["Turbidity"].mean())

print("\nAverage Dissolved Oxygen:")
print(df.groupby("Location")["Dissolved_Oxygen"].mean())


# ==========================================
# 9. MINIMUM VALUES BY LOCATION
# ==========================================

print("\n========== MINIMUM BY LOCATION ==========")

numeric_columns = df.select_dtypes(include="number").columns

print(df.groupby("Location")[numeric_columns].min())


# ==========================================
# 10. MAXIMUM VALUES BY LOCATION
# ==========================================

print("\n========== MAXIMUM BY LOCATION ==========")

print(df.groupby("Location")[numeric_columns].max())


# ==========================================
# 11. FILTERING RECORDS
# ==========================================

print("\n========== FILTERING DATA ==========")

print("\nRecords Where pH > 7.5:")
print(df[df["pH"] > 7.5])

print("\nRecords Where Temperature > 28:")
print(df[df["Temperature"] > 28])

print("\nRecords Where pH < 7:")
print(df[df["pH"] < 7])


# ==========================================
# 12. SORTING RECORDS
# ==========================================

print("\n========== SORTING DATA ==========")

print("\nSorted by pH Ascending:")
print(df.sort_values(by="pH"))

print("\nSorted by pH Descending:")
print(df.sort_values(by="pH", ascending=False))

print("\nSorted by Temperature Descending:")
print(df.sort_values(by="Temperature", ascending=False))


# ==========================================
# 13. HIGHEST AND LOWEST pH RECORDS
# ==========================================

print("\n========== HIGHEST AND LOWEST pH ==========")

highest_ph = df.loc[df["pH"].idxmax()]
lowest_ph = df.loc[df["pH"].idxmin()]

print("\nHighest pH Record:")
print(highest_ph)

print("\nLowest pH Record:")
print(lowest_ph)


# ==========================================
# 14. DATE ANALYSIS
# ==========================================

print("\n========== DATE ANALYSIS ==========")

# Extract year and month
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month
df["Month_Name"] = df["Date"].dt.month_name()

print("\nYear:")
print(df["Year"].unique())

print("\nMonth:")
print(df["Month_Name"].unique())

print("\nRecords After June 2025:")
print(df[df["Date"] > "2025-06-30"])


# ==========================================
# 15. MONTH-WISE RECORD COUNT
# ==========================================

print("\n========== MONTH-WISE ANALYSIS ==========")

print("\nMonthly Records:")
print(df.groupby("Month_Name").size())


# ==========================================
# 16. FINAL SUMMARY
# ==========================================

print("\n========== FINAL SUMMARY ==========")

print("Total Records:", len(df))

print("Total Locations:", df["Location"].nunique())

print("Average pH:", round(df["pH"].mean(), 2))

print("Average Temperature:",
      round(df["Temperature"].mean(), 2))

print("Average Turbidity:",
      round(df["Turbidity"].mean(), 2))

print("Maximum pH:", df["pH"].max())

print("Minimum pH:", df["pH"].min())

