# CUSTOMER CHURN PREDICTION
# DAY 41 - FEATURE ENGINEERING


import pandas as pd
import numpy as np
from pathlib import Path

# Define project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "Customer_Churn_Prediction_8000_Records.csv"

# Load original dataset
df = pd.read_csv(DATA_PATH)

# Display dataset information
print("Dataset loaded successfully!")
print("Dataset Shape:", df.shape)
print("\nOriginal Columns:")
print(df.columns.tolist())


# TASK 1: TENURE GROUP


df["Tenure_Group"] = pd.cut(
    df["TenureMonths"],
    bins=[-1, 12, 36, float("inf")],
    labels=["New", "Medium", "Long-term"]
)



# TASK 2: SPENDING CATEGORY


df["Spending_Category"] = pd.cut(
    df["MonthlyCharges"],
    bins=[
        float("-inf"),
        df["MonthlyCharges"].quantile(0.25),
        df["MonthlyCharges"].quantile(0.75),
        float("inf")
    ],
    labels=["Low", "Medium", "High"],
    include_lowest=True
)



# TASK 3: SUPPORT INTERACTION LEVEL


df["Support_Interaction_Level"] = pd.cut(
    df["SupportCallsLast90Days"],
    bins=[-1, 0, 2, float("inf")],
    labels=["No Interaction", "Low Interaction", "High Interaction"]
)



# TASK 4: HANDLE MISSING VALUES


df["AvgMonthlyDataUsageGB"] = df["AvgMonthlyDataUsageGB"].fillna(
    df["AvgMonthlyDataUsageGB"].median()
)

df["DaysSinceLastContact"] = df["DaysSinceLastContact"].fillna(
    df["DaysSinceLastContact"].median()
)

df["SatisfactionScore"] = df["SatisfactionScore"].fillna(
    df["SatisfactionScore"].median()
)



# TASK 5: USAGE FEATURES


df["Data_Usage_Normalized"] = (
    (df["AvgMonthlyDataUsageGB"] - df["AvgMonthlyDataUsageGB"].min()) /
    (df["AvgMonthlyDataUsageGB"].max() - df["AvgMonthlyDataUsageGB"].min())
)

df["Call_Usage_Normalized"] = (
    (df["AvgMonthlyCalls"] - df["AvgMonthlyCalls"].min()) /
    (df["AvgMonthlyCalls"].max() - df["AvgMonthlyCalls"].min())
)

df["Total_Usage_Activity"] = (
    df["Data_Usage_Normalized"] + df["Call_Usage_Normalized"]
) / 2



# TASK 6: ENGAGEMENT SCORE


df["Satisfaction_Normalized"] = (
    (df["SatisfactionScore"] - 1) / 4
)

df["Support_Engagement_Score"] = (
    1 - (
        df["SupportCallsLast90Days"] /
        df["SupportCallsLast90Days"].max()
    )
)

df["Engagement_Score"] = (
    (df["Total_Usage_Activity"] * 0.40) +
    (df["Satisfaction_Normalized"] * 0.40) +
    (df["Support_Engagement_Score"] * 0.20)
)


print("Feature Engineering Completed Successfully!")


# FEATURE ENGINEERING VALIDATION


print("\nFinal Dataset Shape:", df.shape)

print("\nNewly Created Features:")
print([
    "Tenure_Group",
    "Spending_Category",
    "Support_Interaction_Level",
    "Data_Usage_Normalized",
    "Call_Usage_Normalized",
    "Total_Usage_Activity",
    "Satisfaction_Normalized",
    "Support_Engagement_Score",
    "Engagement_Score"
])

print("\nMissing Values:")
print(df.isnull().sum().sum())

print("\nFirst Five Records:")
print(df.head())

print("\nColumns with Missing Values:")

missing_values = df.isnull().sum()

print(missing_values[missing_values > 0])
# Handle missing categorical values

df["OnlineBackup"] = df["OnlineBackup"].fillna(
    df["OnlineBackup"].mode()[0]
)

print("OnlineBackup missing values handled!")

print("\nRemaining Missing Values:", df.isnull().sum().sum())


# SAVE FEATURE-ENGINEERED DATASET


OUTPUT_PATH = BASE_DIR / "feature_engineered_data.csv"

df.to_csv(OUTPUT_PATH, index=False)

print("\nFeature-engineered dataset saved successfully!")
print("Saved Location:", OUTPUT_PATH)