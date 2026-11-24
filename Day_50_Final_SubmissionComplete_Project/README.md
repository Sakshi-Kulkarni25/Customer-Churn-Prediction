# Customer Churn Prediction

## 1. Project Overview
Customer Churn Prediction is a machine learning project that identifies customers who are likely to discontinue a service. The project uses customer information, service usage, billing details, and interaction history to predict churn.

## 2. Project Objective
The main objective is to build a machine learning model that predicts customer churn and helps businesses take proactive customer-retention measures.

## 3. Problem Statement
Customer churn can cause revenue loss and affect business growth. Identifying customers who may leave allows businesses to understand potential churn risks and plan suitable retention strategies.

## 4. Dataset Description
- Dataset: Customer Churn Prediction
- Total Records: 8,000
- Original Features: 27
- Target Variable: Churn
- Churn Classes: Yes and No

## 5. Technologies Used
- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

## 6. Project Structure
The project is organized into folders for datasets, notebooks, source code, trained models, and reports.

## 7. Data Cleaning
The original dataset contained 464 missing values and no duplicate records. Missing values were handled using appropriate imputation techniques.

After cleaning:
- Records: 8,000
- Features: 27
- Missing Values: 0
- Duplicate Records: 0

## 8. Exploratory Data Analysis
Exploratory Data Analysis was performed to understand customer characteristics, churn distribution, service usage, and customer behaviour.

## 9. Feature Engineering
Additional features were created to improve the dataset and support machine learning analysis. The feature-engineered dataset contains 8,000 records and 36 columns.

## 10. Target Variable Encoding
The target variable was converted into numerical format:
- No = 0
- Yes = 1

## 11. Data Preprocessing
Numerical features were processed using median imputation and StandardScaler. Categorical features were processed using most-frequent imputation and OneHotEncoder.

## 12. Train-Test Split
The dataset was divided using stratified sampling:
- Training Records: 6,400
- Testing Records: 1,600
- Split Ratio: 80:20

## 13. Machine Learning Algorithms
Three machine learning algorithms were developed and evaluated:
1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

## 14. Model Evaluation Metrics
The models were evaluated using:
- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC Score

## 15. Model Comparison
The baseline model results are:

| Model | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 86.06% | 73.72% | 35.07% | 47.53% | 85.67% |
| Decision Tree | 76.69% | 35.88% | 37.50% | 36.67% | 61.39% |
| Random Forest | 84.25% | 57.96% | 45.49% | 50.97% | 82.06% |

## 16. Final Model Selection
Random Forest was selected as the final model because it achieved the highest recall and F1-score among the three baseline models. It provides a useful balance for identifying customers at risk of churn.

## 17. Model Saving and Prediction
The trained Random Forest pipeline was saved using Joblib. A prediction script was developed to load the saved model and generate churn predictions.

## 18. Results and Business Impact
The final model can help businesses identify customers who may be at risk of leaving. These predictions can support targeted retention campaigns, customer engagement, and improved service strategies.

## 19. Limitations and Future Scope
The model's performance depends on the quality and representativeness of the available dataset. Future improvements may include testing additional algorithms, collecting more customer data, improving recall, and deploying the model through a web application.

## 20. How to Run the Project
1. Install the required Python libraries.
2. Open the project notebooks in the recommended execution order.
3. Run the data cleaning and preprocessing steps.
4. Train and evaluate the machine learning models.
5. Run the prediction script using the saved model.

## 21. Author
**Name:** Sakshi Kulkarni  
**Qualification:** M.Sc. Computer Science  
**Internship Organization:** StarCentauri Technologies Pvt. Ltd.

## 22. Project Deliverables
- Project source code
- Jupyter notebooks
- Trained machine learning model
- Prediction script
- Final project report
- Model comparison results