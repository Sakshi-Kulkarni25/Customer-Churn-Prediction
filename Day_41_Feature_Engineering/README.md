# Day 41 – Feature Engineering

## Project: Customer Churn Prediction

### 1. Overview

Feature Engineering is the process of creating meaningful features from existing dataset columns to improve data analysis and prepare the dataset for machine learning.

This task focuses on creating new customer-related features from the original dataset.

### 2. Dataset Information

* Dataset: Customer Churn Prediction
* Total Records: 8,000
* Original Features: 27
* Final Features: 36
* New Engineered Features: 9

### 3. Feature Engineering Tasks

The following features were created:

1. **Tenure_Group** – Categorizes customers based on their tenure.
2. **Spending_Category** – Groups customers according to monthly charges.
3. **Support_Interaction_Level** – Categorizes customers based on support calls.
4. **Data_Usage_Normalized** – Normalized monthly data usage.
5. **Call_Usage_Normalized** – Normalized monthly calling activity.
6. **Total_Usage_Activity** – Combines normalized data and call usage.
7. **Satisfaction_Normalized** – Normalized customer satisfaction score.
8. **Support_Engagement_Score** – A score derived from support call activity.
9. **Engagement_Score** – A combined score based on usage, satisfaction, and support activity.

### 4. Missing Value Handling

Missing numerical values were handled using median imputation, and missing values in the `OnlineBackup` column were handled using mode imputation.

### 5. Tools and Technologies

* Python
* Pandas
* NumPy
* Jupyter Notebook
* VS Code
* Microsoft Excel

### 6. Final Validation

| Validation          |    Result |
| ------------------- | --------: |
| Dataset Shape       | 8000 × 36 |
| Missing Values      |         0 |
| Duplicate Rows      |         0 |
| Engineered Features |         9 |

### 7. Data Leakage Prevention

Only information available at the time of prediction should be used for churn prediction.

For model development, preprocessing parameters such as imputation values and normalization limits should be learned from training data only.

### 8. Project Deliverables

* `05_Feature_Engineering.ipynb`
* `feature_engineering.py`
* `feature_engineered_data.csv`
* `Feature_Dictionary.xlsx`
* `Screenshots/`

### 9. Conclusion

Day 41 Feature Engineering was completed successfully. Nine new features were created, missing values were handled, and the final dataset was validated with 8,000 records and 36 columns.

