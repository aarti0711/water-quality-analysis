
import pandas as pd
import numpy as np
import os

# ==========================================
# 1. LOAD ORIGINAL DATASET
# ==========================================

df = pd.read_csv("dataset/water_quality.csv")

original_count = len(df)

print("\n========== ORIGINAL DATASET ==========")
print(df.head())

print("\nOriginal Dataset Shape:")
print(df.shape)


# ==========================================
# 2. STANDARDIZE COLUMN NAMES
# ==========================================

df.columns = (
    df.columns
    .str.strip()
    .str.upper()
    .str.replace(" ", "_")
)

print("\nStandardized Column Names:")
print(df.columns.tolist())


# ==========================================
# 3. REMOVE EXTRA SPACES
# ==========================================

df["LOCATION"] = df["LOCATION"].astype("string").str.strip()

print("\nUnique Locations:")
print(df["LOCATION"].unique())


# ==========================================
# 4. CONVERT DATE COLUMN
# ==========================================

df["DATE"] = pd.to_datetime(
    df["DATE"],
    errors="coerce"
)

print("\nDate Data Type:")
print(df["DATE"].dtype)


# ==========================================
# 5. CONVERT NUMERIC COLUMNS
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

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

print("\nNumeric Conversion Completed!")


# ==========================================
# 6. CHECK MISSING VALUES
# ==========================================

print("\n========== MISSING VALUE ANALYSIS ==========")

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())


# ==========================================
# 7. CHECK DUPLICATE RECORDS
# ==========================================

print("\n========== DUPLICATE ANALYSIS ==========")

print("Duplicate Count:")
print(df.duplicated().sum())

duplicates = df[df.duplicated()]

print("\nDuplicate Records:")
print(duplicates)


# ==========================================
# 8. REPLACE MISSING PH WITH AVERAGE
# ==========================================

print("\n========== PH CLEANING ==========")

print("Missing PH Before Cleaning:")
print(df["PH"].isnull().sum())

average_ph = df["PH"].mean()

if pd.notna(average_ph):
    df["PH"] = df["PH"].fillna(average_ph)

print("Average PH:", average_ph)

print("Missing PH After Cleaning:")
print(df["PH"].isnull().sum())


# ==========================================
# 9. REPLACE OTHER MISSING VALUES
# ==========================================

print("\n========== MISSING VALUE HANDLING ==========")

# Replace missing numeric values with median
for column in numeric_columns:
    median_value = df[column].median()

    if pd.notna(median_value):
        df[column] = df[column].fillna(median_value)

# Remove records with missing Date or Location
df = df.dropna(
    subset=["DATE", "LOCATION"]
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())


# ==========================================
# 10. REMOVE DUPLICATE RECORDS
# ==========================================

print("\n========== REMOVE DUPLICATES ==========")

df = df.drop_duplicates()

print("Duplicates After Removing:")
print(df.duplicated().sum())


# ==========================================
# 11. DISPLAY NEGATIVE TURBIDITY
# ==========================================

print("\n========== NEGATIVE TURBIDITY CHECK ==========")

negative_turbidity = df[df["TURBIDITY"] < 0]

print("Negative Turbidity Records:")
print(negative_turbidity)

print("Total Negative Turbidity Records:")
print(len(negative_turbidity))


# ==========================================
# 12. VALIDATE WATER QUALITY PARAMETERS
# ==========================================

print("\n========== DATA VALIDATION ==========")

# PH should be between 0 and 14
invalid_ph = (
    (df["PH"] < 0) |
    (df["PH"] > 14)
)

print("Invalid PH Records:")
print(df[invalid_ph])

df.loc[invalid_ph, "PH"] = np.nan


# Negative measurements are flagged as invalid
non_negative_columns = [
    "TEMPERATURE",
    "TURBIDITY",
    "DISSOLVED_OXYGEN",
    "CONDUCTIVITY",
    "TDS",
    "HARDNESS"
]

for column in non_negative_columns:

    invalid_values = df[column] < 0

    print(f"\nInvalid {column} Records:")
    print(df[invalid_values])

    df.loc[invalid_values, column] = np.nan


# Replace newly invalid values using median
for column in numeric_columns:

    median_value = df[column].median()

    if pd.notna(median_value):
        df[column] = df[column].fillna(median_value)


# ==========================================
# 13. PRACTICE EXERCISE 1
# FIND MISSING TEMPERATURE VALUES
# ==========================================

print("\n========== EXERCISE 1 ==========")

print("Missing Temperature Values:")
print(df["TEMPERATURE"].isnull().sum())


# ==========================================
# 14. PRACTICE EXERCISE 2
# REPLACE MISSING TEMPERATURE WITH MEDIAN
# ==========================================

print("\n========== EXERCISE 2 ==========")

temperature_median = df["TEMPERATURE"].median()

df["TEMPERATURE"] = df["TEMPERATURE"].fillna(
    temperature_median
)

print("Temperature Median:", temperature_median)

print("Missing Temperature After Cleaning:")
print(df["TEMPERATURE"].isnull().sum())


# ==========================================
# 15. PRACTICE EXERCISE 3
# REMOVE RECORDS WHERE PH > 14
# ==========================================

print("\n========== EXERCISE 3 ==========")

invalid_ph_records = df[df["PH"] > 14]

print("Records Where PH > 14:")
print(invalid_ph_records)

df = df[df["PH"] <= 14]


# ==========================================
# 16. PRACTICE EXERCISE 4
# FIND RECORDS WHERE TDS > 400
# ==========================================

print("\n========== EXERCISE 4 ==========")

high_tds = df[df["TDS"] > 400]

print("Records Where TDS > 400:")
print(high_tds)


# ==========================================
# 17. REMOVE REMAINING INCOMPLETE RECORDS
# ==========================================

df = df.dropna(
    subset=numeric_columns
)


# ==========================================
# 18. COMPARE ORIGINAL AND CLEANED ROWS
# ==========================================

print("\n========== ROW COUNT COMPARISON ==========")

cleaned_count = len(df)

print("Original Rows:", original_count)

print("Cleaned Rows:", cleaned_count)

print("Removed Rows:", original_count - cleaned_count)


# ==========================================
# 19. FINAL DATA QUALITY CHECK
# ==========================================

print("\n========== FINAL DATA QUALITY CHECK ==========")

print("\nFinal Dataset:")
print(df.head())

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nFinal Data Types:")
print(df.dtypes)


# ==========================================
# 20. SAVE CLEANED DATASET
# ==========================================

os.makedirs("dataset", exist_ok=True)

df.to_csv(
    "dataset/cleaned_water_quality.csv",
    index=False
)

print("\nCleaned Dataset Saved:")
print("dataset/cleaned_water_quality.csv")


# ==========================================
# 21. SAVE FINAL VALID DATASET
# ==========================================

df.to_csv(
    "dataset/final_water_quality.csv",
    index=False
)

print("\nFinal Dataset Saved:")
print("dataset/final_water_quality.csv")


# ==========================================
# FINAL MESSAGE
# ==========================================

print("\n===================================")
print("WATER QUALITY DATA CLEANING DONE!")