import pandas as pd

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

# Load Feature-Engineered Dataset

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = (
    BASE_DIR.parent
    / "Day_41_Feature_Engineering"
    / "feature_engineered_data.csv"
)

df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully!")
print("Dataset Shape:", df.shape)
print(df.head())

# Separate Features and Target

y = df["Churn"]

X = df.drop(columns=["Churn", "CustomerID"])

# Remove features calculated using full-dataset information
leakage_features = [
    "Spending_Category",
    "Data_Usage_Normalized",
    "Call_Usage_Normalized",
    "Total_Usage_Activity",
    "Satisfaction_Normalized",
    "Support_Engagement_Score",
    "Engagement_Score"
]

X = X.drop(columns=leakage_features)

# Convert target into binary values
y = y.map({"No": 0, "Yes": 1})

print("Feature and Target Separation Completed!")
print("Features Shape:", X.shape)
print("Target Shape:", y.shape)
print("Target Values:")
print(y.value_counts())

# Identify Numerical and Categorical Features

numeric_features = X.select_dtypes(
    include=["int64", "float64"]
).columns.tolist()

categorical_features = X.select_dtypes(
    include=["object", "str", "category", "bool"]
).columns.tolist()

print("Numerical Features:", len(numeric_features))
print("Categorical Features:", len(categorical_features))

print("\nNumerical Columns:")
print(numeric_features)

print("\nCategorical Columns:")
print(categorical_features)

# Numerical Preprocessing Pipeline

numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

print("\nNumerical Preprocessing Pipeline Created Successfully!")

# Categorical Preprocessing Pipeline

categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore"))
])

print("Categorical Preprocessing Pipeline Created Successfully!")

# Combine Numerical and Categorical Pipelines

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_features),
        ("cat", categorical_transformer, categorical_features)
    ]
)

print("Combined Preprocessing Pipeline Created Successfully!")

# Split Dataset into Training and Testing Sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Train-Test Split Completed!")
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# Apply Preprocessing Pipeline

X_train_preprocessed = preprocessor.fit_transform(X_train)

X_test_preprocessed = preprocessor.transform(X_test)

print("\nPreprocessing Completed Successfully!")

print("Training Data Shape:", X_train_preprocessed.shape)
print("Testing Data Shape:", X_test_preprocessed.shape)

# Final Preprocessing Validation

print("\nFINAL PREPROCESSING VALIDATION")

print("Training Shape:", X_train_preprocessed.shape)
print("Testing Shape:", X_test_preprocessed.shape)

print(
    "Same Number of Features:",
    X_train_preprocessed.shape[1] == X_test_preprocessed.shape[1]
)

print("Training Target Shape:", y_train.shape)
print("Testing Target Shape:", y_test.shape)

print("\nDay 42 Preprocessing Completed Successfully!")