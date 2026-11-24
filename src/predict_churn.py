import pandas as pd
import joblib
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "random_forest.pkl"

DATA_PATH = (
    BASE_DIR
    / "Day_41_Feature_Engineering"
    / "feature_engineered_data.csv"
)

OUTPUT_PATH = BASE_DIR / "reports" / "churn_predictions.csv"


# Step 1: Load trained Random Forest model
model = joblib.load(MODEL_PATH)

print("Random Forest Model Loaded Successfully!")


# Step 2: Load customer dataset
df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)


# Step 3: Prepare input features
drop_columns = [
    "Churn",
    "CustomerID",
    "Spending_Category",
    "Data_Usage_Normalized",
    "Call_Usage_Normalized",
    "Total_Usage_Activity",
    "Satisfaction_Normalized",
    "Support_Engagement_Score",
    "Engagement_Score"
]

X = df.drop(
    columns=drop_columns,
    errors="ignore"
)

print("Input Features Shape:", X.shape)


# Step 4: Generate predictions
predictions = model.predict(X)

probabilities = model.predict_proba(X)[:, 1]


# Step 5: Create prediction results
results = pd.DataFrame({
    "Predicted_Churn": predictions,
    "Churn_Probability": probabilities
})

results["Predicted_Churn"] = results["Predicted_Churn"].map({
    0: "No",
    1: "Yes"
})


# Step 6: Save prediction results
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

results.to_csv(OUTPUT_PATH, index=False)


# Step 7: Display results
print("\n========== PREDICTION RESULTS ==========")

print(results.head(10))

print("\nTotal Customers:", len(results))

print(
    "Predicted Churn:",
    (predictions == 1).sum()
)

print(
    "Predicted No Churn:",
    (predictions == 0).sum()
)

print("\nPredictions Generated Successfully!")

print("Saved Location:", OUTPUT_PATH)