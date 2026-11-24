# Customer Churn Prediction — EDA Findings

## 1. Project Overview
Exploratory Data Analysis (EDA) was performed to understand
customer churn patterns and identify factors associated with churn.

## 2. Dataset Overview
- Total customers: 8000
- Original dataset columns: 27
- Retained customers: 6560
- Churned customers: 1440
- Retained customer percentage: 82.0%
- Customer churn percentage: 18.0%

## 3. Key Findings

### Monthly Charges
- Average monthly charges for retained customers: 84.07
- Average monthly charges for churned customers: 88.09

### Customer Support
- Average support calls for retained customers: 0.56
- Average support calls for churned customers: 0.9

### Contract-wise Churn Rate
Churn              No    Yes
ContractType                
Month-to-month  72.17  27.83
One year        92.59   7.41
Two year        96.28   3.72

Month-to-month contracts have the highest observed churn rate,
at 27.83%.

## 4. Visualizations
1. Customer Churn Distribution
2. Customer Churn by Tenure Group
3. Customer Churn by Contract Type
4. Monthly Charges by Churn Status
5. Customer Churn by Payment Method
6. Support Calls by Churn Status
7. Contract-wise Churn Rate

## 5. Conclusion
The analysis identifies differences between retained and churned
customers. Contract type, monthly charges, and support calls are
useful areas for further investigation.

These findings indicate associations and do not establish causation.

## 6. Next Steps
- Perform additional exploratory analysis.
- Prepare suitable features for machine learning.
- Train and evaluate customer churn classification models.
