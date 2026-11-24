# Customer Churn Prediction

## 1. Project Title
**Customer Churn Prediction Using Machine Learning**

## 2. Project Overview
This project focuses on predicting customer churn using machine learning techniques. It analyzes customer information, service usage, account details, and customer behavior to identify customers who are likely to discontinue a service.

## 3. Business Problem
Customer churn is a major challenge for businesses because losing existing customers can reduce revenue and increase customer acquisition costs.

The objective is to identify customers who are likely to leave so that businesses can take preventive retention actions.

## 4. Objectives
- Understand customer data and identify churn patterns.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Perform statistical analysis.
- Apply feature engineering and encoding.
- Build and compare machine learning models.
- Evaluate model performance.
- Generate customer churn predictions.

## 5. Dataset Description
- Dataset: Customer Churn Prediction Dataset
- Original Records: 8,000
- Original Features: 27
- Target Variable: Churn
- Target Classes: Yes and No

The dataset contains customer demographics, service details, usage information, charges, satisfaction scores, and churn status.

## 6. Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- SQL
- Jupyter Notebook
- VS Code
- Joblib
- Git and GitHub

## 7. Project Structure
```text
Customer_Churn_Prediction/
│
├── Data/
│   ├── Raw/
│   └── Processed/
│
├── notebooks/
│   ├── 01_Dataset_Understanding.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   ├── 03_Churn_EDA.ipynb
│   ├── 04_Statistical_Analysis.ipynb
│   ├── 05_Feature_Engineering.ipynb
│   ├── 06_Preprocessing.ipynb
│   ├── 07_Train_Test_Split.ipynb
│   ├── 08_Logistic_Regression.ipynb
│   ├── 09_Decision_Tree.ipynb
│   ├── 10_Random_Forest.ipynb
│   ├── 11_Model_Evaluation.ipynb
│   ├── 12_Hyperparameter_Tuning.ipynb
│   ├── 13_Feature_Importance.ipynb
│   └── 14_Day_50_Project_Integration.ipynb
│
├── src/
│   ├── clean_data.py
│   ├── preprocessing.py
│   └── predict_churn.py
│
├── models/
│   ├── logistic_regression.pkl
│   └── random_forest.pkl
│
├── reports/
│
├── README.md
└── requirements.txt
```

## 8. Data Cleaning Process
The original dataset contained 8,000 records and 27 columns.

Data cleaning activities included:
- Identifying missing values.
- Checking duplicate records.
- Handling missing numerical values using median imputation.
- Handling missing categorical values.
- Verifying the cleaned dataset.

**Cleaning Results:**
- Original Records: 8,000
- Missing Values Before Cleaning: 464
- Duplicate Rows: 0
- Missing Values After Cleaning: 0
- Final Dataset Shape: 8,000 × 27

## 9. Exploratory Data Analysis (EDA)
EDA was performed to understand customer characteristics and churn patterns.

Activities included:
- Analyzing churn distribution.
- Studying numerical and categorical features.
- Visualizing customer behavior.
- Identifying relationships between customer attributes and churn.

**Churn Distribution:**
- No Churn: 6,560 customers
- Churn: 1,440 customers

## 10. Feature Engineering
Feature engineering was performed to create useful features and improve the machine learning workflow.

Activities included:
- Creating additional customer-related features.
- Categorizing customer tenure.
- Creating support interaction levels.
- Preparing numerical and categorical features.

The feature-engineered dataset contained 8,000 records and 36 columns.

## 11. Machine Learning Workflow
The following workflow was followed:

1. Dataset understanding
2. Data cleaning
3. Exploratory Data Analysis
4. Statistical analysis
5. Feature engineering
6. Encoding and scaling
7. Train-test splitting
8. Model development
9. Model evaluation
10. Hyperparameter tuning
11. Feature importance analysis
12. Final model validation

The dataset was divided into:
- Training Data: 6,400
