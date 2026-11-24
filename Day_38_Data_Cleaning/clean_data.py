import pandas as pd
from pathlib import Path

# Define project paths
PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "Data" / "Raw" / "Customer_Churn_Prediction.csv"
OUTPUT_PATH = PROJECT_DIR / "notebooks" / "cleaned_customer_churn.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

print("Original dataset shape:", df.shape)
print("Missing values before cleaning:", df.isnull().sum().sum())

# Handle missing numerical values using the median
numerical_columns = [
    "SatisfactionScore",
    "AvgMonthlyDataUsageGB",
    "DaysSinceLastContact"
]

for column in numerical_columns:
    df[column] = df[column].fillna(df[column].median())

# Handle missing categorical values
df["OnlineBackup"] = df["OnlineBackup"].fillna("Unknown")

# Correct data types
df["SatisfactionScore"] = df["SatisfactionScore"].astype("int64")
df["DaysSinceLastContact"] = df["DaysSinceLastContact"].astype("int64")

# Check duplicate rows
duplicate_count = df.duplicated().sum()
print("Duplicate rows found:", duplicate_count)

# No duplicate rows were found in the investigation,
# so no records need to be removed.

# Save cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

print("\nData cleaning completed successfully!")
print("Cleaned dataset shape:", df.shape)
print("Missing values after cleaning:", df.isnull().sum().sum())
print("Cleaned dataset saved to:", OUTPUT_PATH)



