# Heart Disease Risk Analytics Dashboard

## Overview

This Power BI dashboard presents an interactive analysis
of coronary heart disease risk factors, patient characteristics,
and machine learning model performance.

The dashboard complements the Heart Disease Risk Predictor
developed using Python and Streamlit.

**Note:** this report was built on an earlier 15-feature version of the model (the Feature Importance page includes `education`). The deployed Streamlit app and the main project README use a refined 10-feature version chosen later, which performs equivalently but excludes `education` — see the [main README](../README.md#selected-inputs) for details.

## Dashboard Pages

### 1. Executive Dashboard
- Patient population overview
- Heart disease prevalence
- Average age and blood pressure analysis

### 2. Patient Risk Segmentation
- Low, medium, and high-risk groups
- Distribution of predicted risk

### 3. Risk Factor Analysis
- Glucose levels
- Cholesterol levels
- Body Mass Index (BMI)
- Smoking status

### 4. Machine Learning Performance
- ROC-AUC comparison
- Recall and F1-score comparison
- Model performance summary

### 5. Feature Importance
- Ranking of important predictors
- Direction of feature contributions

### 6. Patient Explorer
- Interactive patient filtering
- Risk probability analysis
- Patient-level data exploration

## Tools Used

- Microsoft Power BI
- Python
- SQL
- Machine Learning

## Author

Simbarashe Mupazviribwo
BSc (Hons) Applied Statistics
Midlands State University

---

## Dashboard Gallery

The Power BI report contains six interactive pages covering
patient characteristics, cardiovascular risk factors,
machine learning performance, and patient-level risk exploration.

### Executive Dashboard
![Executive Dashboard](Screenshot%202026-12-16%20201745.png)
*3,656 patients, 15.24% developed CHD within 10 years , the baseline rate every model in this project is measured against.*

### Patient Risk Segmentation
![Patient Risk Segmentation](Screenshot%202026-12-16%20201827.png)
*1,607 patients land in the Low band, 1,074 Moderate, 975 High , bands set so the observed CHD rate climbs from 5.3% to 15.8% to 31.0% across them (see the main README's calibration note).*

### Risk Factor Analysis
![Risk Factor Analysis](Screenshot%202026-12-16%20201854.png)
*Patients who developed CHD show higher average glucose, cholesterol and BMI than those who didn't , real but modest gaps, which is why no single factor dominates the model.*

### Machine Learning Performance
![Machine Learning Performance](Screenshot%202026-12-16%20201924.png)
*All six models cluster in a narrow 0.69–0.74 ROC-AUC band , the reason the simpler, more interpretable logistic regression was chosen for deployment instead of a more complex one.*

### Feature Importance
![Feature Importance](Screenshot%202026-12-16%20201949.png)
*Age and systolic blood pressure dominate the model's predictions. Education showed a negative coefficient in the fitted Logistic Regression model. This indicates a negative association with the model's predicted CHD outcome after accounting for the other included variables. It should not be interpreted as a causal effect.*

### Patient Explorer
![Patient Explorer](Screenshot%202026-12-16%20202015.png)
*Filter by gender, smoking, hypertension or diabetes to see average risk shift across subgroups , The average adjusted predicted risk was 15.32%, compared with an observed CHD prevalence of 15.24%. Individual probability calibration requires further validation.*
