
import pandas as pd
from pathlib import Path

# =====================================
# 1. DEFINE PROJECT PATHS
# =====================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_DIR / "Data" / "Raw" / "Customer_Churn_Prediction.csv"
)

OUTPUT_PATH = (
    PROJECT_DIR / "Data" / "Processed" / "cleaned_customer_churn.csv"
)

# =====================================
# 2. LOAD DATASET
# =====================================

df = pd.read_csv(DATA_PATH)

print("Original Dataset Shape:", df.shape)
print("Missing Values Before Cleaning:", df.isnull().sum().sum())

# =====================================
# 3. HANDLE NUMERICAL MISSING VALUES
# =====================================

numerical_columns = [
    "SatisfactionScore",
    "AvgMonthlyDataUsageGB",
    "DaysSinceLastContact"
]

for column in numerical_columns:
    df[column] = df[column].fillna(df[column].median())

# =====================================
# 4. HANDLE CATEGORICAL MISSING VALUES
# =====================================

df["OnlineBackup"] = df["OnlineBackup"].fillna("Unknown")

# =====================================
# 5. CORRECT DATA TYPES
# =====================================

df["SatisfactionScore"] = df["SatisfactionScore"].astype("int64")
df["DaysSinceLastContact"] = df["DaysSinceLastContact"].astype("int64")

# =====================================
# 6. CHECK DUPLICATES
# =====================================

duplicate_count = df.duplicated().sum()

print("Duplicate Rows Found:", duplicate_count)

# =====================================
# 7. SAVE CLEANED DATASET
# =====================================

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

# =====================================
# 8. FINAL VALIDATION
# =====================================

print("\n========== DATA CLEANING SUMMARY ==========")

print("Cleaned Dataset Shape:", df.shape)
print("Missing Values After Cleaning:", df.isnull().sum().sum())
print("Duplicate Rows:", df.duplicated().sum())

print("\nData Cleaning Completed Successfully!")
print("Saved Location:", OUTPUT_PATH)

print("\nFirst Five Records:")
print(df.head())