❤️ Heart Disease Risk Predictor
An end-to-end Data Science project that predicts a person's 10-year risk of developing Coronary Heart Disease (CHD) using clinical and lifestyle information.

The project combines SQL, exploratory data analysis, machine learning, Power BI, and Streamlit deployment into a single workflow. The final result is an interactive web application that allows users to estimate heart disease risk while understanding the key factors driving that prediction.

🌐 Live Application
Streamlit App:

https://heart-disease-risk-predictor-zww3fcoutvxnj3tg8quswa.streamlit.app/

Problem Statement
Heart disease remains one of the leading causes of illness and death worldwide. Early identification of individuals at increased cardiovascular risk can support preventive interventions and better health outcomes.

Healthcare providers often collect routine measurements such as age, blood pressure, cholesterol levels, glucose levels, smoking habits, and medical history. The challenge is determining how these factors interact to influence a person's future risk of heart disease.

The objective of this project was to build an interpretable machine learning solution capable of estimating a person's probability of developing coronary heart disease within the next 10 years using routinely available health information.

Project Objectives
This project aimed to:

Explore and understand cardiovascular risk factors.
Identify the strongest predictors of future heart disease.
Compare multiple machine learning algorithms.
Improve model performance using feature selection techniques.
Build interactive business intelligence dashboards using Power BI.
Deploy a user-friendly web application using Streamlit.
Present findings in a transparent and interpretable way.
End-to-End Workflow
MySQL Database
       ↓
Data Cleaning
       ↓
Exploratory Data Analysis
       ↓
Feature Engineering
       ↓
Feature Selection (RFE)
       ↓
Machine Learning Model Comparison
       ↓
Cross Validation
       ↓
Power BI Dashboard
       ↓
Streamlit Deployment
Dataset Overview
Metric	Value
Records	3,656
Features	15
Target Variable	TenYearCHD
Positive Cases	557
Negative Cases	3,099
Disease Prevalence	15.24%
The dataset contains demographic, clinical, and behavioural factors commonly associated with cardiovascular disease risk.

Examples include:

Age
Sex
Smoking status
Cigarettes per day
Blood pressure
Cholesterol
Glucose
Body Mass Index (BMI)
Diabetes status
Hypertension status
Exploratory Data Analysis
The data was examined for:

Missing values
Duplicates
Outliers
Feature distributions
Correlations
Class imbalance
Key observations included:

No missing values
No duplicate records
Significant class imbalance (15.24% positive cases)
Age and blood pressure showed the strongest relationships with heart disease risk
Several extreme observations were clinically plausible and therefore retained
Machine Learning Models Evaluated
The following algorithms were compared:

Logistic Regression
Balanced Logistic Regression
Balanced Logistic Regression + RFE
Linear Support Vector Machine (SVM)
Random Forest
XGBoost
Model Performance
Model	ROC-AUC	Recall	Precision
Logistic Regression	-	0.143	0.727
Balanced Logistic Regression	0.734	0.679	0.287
Balanced Logistic + RFE	0.733	0.670	0.287
Linear SVM	0.735	0.696	0.279
Random Forest	0.711	0.268	0.411
XGBoost	0.694	0.500	0.284
Cross Validation
5-fold cross validation produced:

Mean ROC-AUC = 0.734
Standard Deviation = 0.017
indicating stable model performance.

Why Balanced Logistic Regression + RFE?
Although Linear SVM achieved the highest ROC-AUC, the difference was negligible.

Balanced Logistic Regression with Recursive Feature Elimination was selected because it:

Produced comparable performance
Required fewer variables
Remained highly interpretable
Provided explainable risk estimates
Was easier to communicate to non-technical stakeholders
Key Findings
1. Age was the strongest predictor
Older individuals exhibited substantially higher risk of developing heart disease.

2. Blood pressure matters
Systolic blood pressure emerged as one of the most influential clinical variables.

3. Cholesterol and glucose contribute to risk
Higher cholesterol and glucose levels were consistently associated with greater heart disease risk.

4. Smoking intensity matters more than smoking status
The number of cigarettes smoked per day provided more predictive value than smoking status alone.

5. Simpler models performed surprisingly well
More complex models such as Random Forest and XGBoost did not significantly outperform simpler linear approaches.

Power BI Dashboard
A multi-page Power BI dashboard was developed to communicate results.

Executive Dashboard
Disease prevalence
Patient risk segmentation
Average age comparison
Blood pressure comparison
Risk Factor Analysis
Glucose analysis
Cholesterol analysis
BMI analysis
Smoking analysis
Machine Learning Performance
ROC-AUC comparison
Recall comparison
F1-score comparison
Model ranking table
Feature Importance
Predictor ranking
Model coefficient interpretation
Patient Explorer
Interactive filtering
Risk segmentation
Patient-level exploration
Streamlit Application Features
The deployed application:

✅ Estimates 10-year CHD risk

✅ Accepts cholesterol and glucose in multiple units

✅ Displays risk categories

✅ Explains prediction drivers

✅ Provides "What-if" scenario analysis

✅ Includes model documentation

✅ Includes validation checks and warnings

Technologies Used
Data Storage
MySQL
Data Analysis
Python
Pandas
NumPy
Machine Learning
Scikit-Learn
XGBoost
Visualization
Matplotlib
Seaborn
Power BI
Deployment
Streamlit
GitHub
Project Structure
Heart-Disease-Risk-Prediction/

│
├── heart_disease_app.py
├── heart_disease_model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
├── README.md
│
├── powerbi/
│
├── screenshots/
│
└── data/
Limitations
Based on a single study dataset.
Applicable primarily to adults similar to those represented in the training data.
Not a substitute for medical assessment.
Does not include family history, physical activity, diet, kidney disease, or other important cardiovascular risk factors.
Model performance is moderate rather than perfect (ROC-AUC ≈ 0.73).
Future Improvements
Potential future work includes:

Additional cardiovascular datasets
Model calibration studies
Automated retraining pipelines
API deployment
Mobile-friendly interface
Integration with electronic health systems
Running Locally
Install dependencies:

pip install -r requirements.txt
Start Streamlit:

streamlit run heart_disease_app.py
Author
Simbarashe Mupazviribwo

BSc (Hons) Applied Statistics
Midlands State University

Areas of Interest
Data Science
Machine Learning
Business Intelligence
Predictive Analytics
Artificial Intelligence
⚠️ Disclaimer: This project was developed for educational and portfolio purposes. It is not a medical device and should not be used for diagnosis or treatment decisions.
