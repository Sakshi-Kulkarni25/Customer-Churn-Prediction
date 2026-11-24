# Day 37 — Dataset Understanding

## Project Overview

This task focuses on understanding the Customer Churn Prediction dataset before performing data cleaning and model development.

## Dataset Overview

* **Dataset Name:** Customer Churn Prediction Dataset
* **Total Records:** 8,000
* **Total Columns:** 27
* **Target Variable:** `Churn`
* **Tools Used:** Python, Pandas, NumPy, Matplotlib, Microsoft Excel

## Objectives

* Load and inspect the dataset using Pandas.
* Understand the dataset structure and column names.
* Identify numerical and categorical features.
* Examine the target variable and its distribution.
* Identify missing values and duplicate records.
* Create a data dictionary.
* Prepare a dataset understanding report.

## Key Findings

### 1. Dataset Structure

* Total records: 8,000
* Total columns: 27
* Numerical columns: 9
* Categorical/text columns: 18

### 2. Target Variable — Churn

* No Churn: 6,560 customers (82%)
* Churn: 1,440 customers (18%)

### 3. Data Quality

* Total missing values: 464
* Duplicate records: 0

Missing values were identified during this task. Data cleaning and missing-value treatment will be performed in a subsequent step.

## Deliverables

1. `01_Dataset_Profiling.ipynb` — Dataset profiling notebook.
2. `Data_Dictionary.xlsx` — Column descriptions, data types, and roles.
3. `Target_Distribution.png` — Visualization of the target variable distribution.
4. `Dataset_Understanding_Report.docx` — Summary of dataset findings.
5. `Screenshots/` — Supporting screenshots of the analysis.

## Conclusion

The dataset was successfully loaded and explored. Its structure, feature types, target distribution, missing values, and duplicate records were examined. These findings provide a foundation for the next stages of the Customer Churn Prediction project.
