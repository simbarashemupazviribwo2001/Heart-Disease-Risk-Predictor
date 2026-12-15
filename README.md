# Heart Disease Risk Predictor

A web app that estimates a person's 10-year risk of coronary heart disease (CHD) from routine measurements such as age, blood pressure, cholesterol and smoking. The project runs end to end: data stored in MySQL, analysis and modelling in Python, an interactive Streamlit app, and a Power BI dashboard.

**Live app:** https://heart-disease-risk-predictor-zww3fcoutvxnj3tg8quswa.streamlit.app/

![The risk calculator showing an estimate and the factors behind it](images/app-result.png)

> **Educational project, not a medical device.** The model learns from one public dataset and has not been clinically validated. It cannot diagnose heart disease. Anyone worried about their heart health should talk to a doctor or nurse.

## What the app does

- Collects 10 inputs: sex, age, education level, current smoker, cigarettes per day, blood pressure medication, hypertension, total cholesterol, systolic blood pressure and glucose.
- Accepts cholesterol and glucose in mg/dL or mmol/L and converts them for the model.
- Returns an estimated 10-year risk as a percentage, with a Low (under 10%), Moderate (10 to 20%) or High (20% or more) band.
- Shows which inputs pushed the estimate up or down compared with an average person, using the model's coefficients.
- Shows a small "what if" table: how the estimate would change with no smoking, 10 mmHg lower systolic pressure, or 20 mg/dL lower cholesterol.
- Warns about values outside the range the model was trained on (ages 32 to 70, for example) and about contradictory entries.

The form is built from the saved feature list, so retraining with a different set of features changes the form without any code changes.

## Project at a glance

| | |
|---|---|
| Data | 3,656 complete patient records, 15 columns, from a public Framingham-style heart study dataset |
| Target | CHD within 10 years: 557 cases (15.2%) and 3,099 non-cases |
| Final model | Logistic regression on 10 features chosen by recursive feature elimination |
| Performance | ROC-AUC 0.733 on the test set, 0.734 ± 0.017 in 5-fold cross-validation |
| Tools | MySQL, Python (pandas, scikit-learn, XGBoost, matplotlib, seaborn), Streamlit, Power BI |

## How it was built

1. **Data.** The records were loaded from a MySQL database into pandas. There were no missing values or duplicate rows.
2. **Exploration.** I looked at distributions, skew, outliers and correlations. The outliers were plausible clinical readings (high blood pressure, high glucose) from the patients who matter most, so I kept them.
3. **Modelling.** A stratified 80/20 split, with the scaler fitted on the training data only. I compared five models: logistic regression, logistic regression with balanced class weights, random forest, XGBoost and a linear SVM.
4. **Feature selection.** Recursive feature elimination reduced 15 features to 10 with no loss in performance (ROC-AUC 0.733 against 0.734 for the full model). A selection based on mutual information performed clearly worse (0.700), because it dropped sex and smoking intensity.
5. **Validation.** Five-fold cross-validation on the training set gave a mean ROC-AUC of 0.734, which matches the test result.
6. **App and dashboard.** The model, scaler and feature list are saved with joblib and loaded by the Streamlit app. A Power BI dashboard covers the data, the model comparison and the feature importance.

## Results

All figures are from the held-out test set (732 patients, 112 with CHD) at each model's default cutoff.

| Model | ROC-AUC | Recall | Precision |
|---|---|---|---|
| Logistic regression | not computed | 0.143 | 0.727 |
| Balanced logistic regression | 0.734 | 0.679 | 0.287 |
| **Balanced logistic regression + RFE (used in the app)** | **0.733** | **0.670** | **0.287** |
| Linear SVM | 0.735 | 0.696 | 0.279 |
| Random forest | 0.711 | 0.268 | 0.411 |
| XGBoost | 0.694 | 0.500 | 0.284 |

Recall is the share of real CHD cases the model flagged. Precision is the share of flagged people who really developed CHD.

## What I found

- **Accuracy is misleading on imbalanced data.** Predicting "no CHD" for everyone is right 85% of the time. The default logistic regression reached 86% accuracy but found only 14% of real cases.
- **Age and systolic blood pressure matter most.** In the final model, each extra year of age raises the odds of CHD by roughly 7%, and each extra mmHg of systolic pressure by roughly 1.4%, with other inputs held constant. These are associations in this dataset, not proven causes.
- **Smoking status alone is a weak signal here.** The CHD rate was 15.9% in smokers and 14.6% in non-smokers. Cigarettes per day carries more of the smoking effect.
- **The data sets a ceiling.** Five different algorithms all landed between 0.69 and 0.735 ROC-AUC, so a more complex model would not help much. I kept the simplest one, which also gives probabilities that are easy to explain.
- **Balanced class weights inflate probabilities.** They help the model find more cases, but they push every predicted probability well above the real 15% rate. The app therefore rescales the model's output back to the dataset's actual rate, which keeps the ranking of people unchanged.

## Limitations

- One dataset, one study population, and ages 32 to 70 only.
- An AUC of about 0.73 is a moderate ability to separate higher-risk from lower-risk people. A low estimate is not a guarantee.
- The test set was used to compare several models and feature sets, so the test figures are slightly optimistic. The cross-validated figure is the more reliable one.
- The model does not know about family history, diet, exercise, kidney disease or many other factors.
- Only complete records were used.

## Run it locally

```
pip install -r requirements.txt
streamlit run heart_disease_app.py
```

The pinned versions in `requirements.txt` match the environment the model was trained in. The saved model may not load with a very different scikit-learn version.

## Project structure

```
heart_disease_app.py        Streamlit app
heart_disease_model.pkl     trained logistic regression
scaler.pkl                  fitted StandardScaler
features.pkl                feature names, in training order
requirements.txt            pinned dependencies
```

_Add the notebook, the dashboard screenshots and any other folders here as you add them to the repository._

## Data

Public Framingham-style heart study dataset: _add the link to where you downloaded it_.

## Author

_Your name_ · _link to your GitHub or LinkedIn_
