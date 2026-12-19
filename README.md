# ❤️ Heart Disease Risk Predictor
 
**An end-to-end SQL, Python, machine learning, Power BI and Streamlit project exploring 10-year coronary heart disease (CHD) risk.**
 
What can routine measurements such as age, blood pressure, cholesterol and smoking history tell us about future heart disease risk? I built this project to investigate that question, compare predictive models, and make the results understandable through an interactive dashboard and web app.
 
**[Try the live Streamlit app](https://heart-disease-risk-predictor-zww3fcoutvxnj3tg8quswa.streamlit.app/)** · **[Explore the Power BI dashboard and screenshots](powerbi/README.md)** · **[SQL analysis](sql/heart-disease-schema.sql)** · **[Analysis notebook](notebooks/01_data_extraction_and_eda.ipynb)**
 
> **Educational demonstration, not a medical device.** The model has not been clinically validated and must not be used for diagnosis, treatment or individual medical decisions. Consult a qualified healthcare professional for personal advice.
 
## The problem
 
Routine health records contain signals relevant to cardiovascular outcomes, but turning those measurements into a useful estimate is not straightforward. The data are imbalanced, some observations are extreme, and a model that looks accurate overall may miss most of the people who later develop CHD.
 
I wanted to answer three practical questions:
 
1. Which patient characteristics are associated with the recorded 10-year CHD outcome?
2. Can an interpretable model identify positive cases more effectively than a default classifier?
3. Can the analysis be shared in a way that people can explore, rather than as notebook output alone?
 
## Objectives
 
- Explore and validate the dataset in MySQL and Python.
- Examine distributions, outliers, class balance and risk-factor associations.
- Compare linear, tree-based and support-vector classifiers using appropriate metrics.
- Test feature engineering and selection without assuming that more features mean better predictions.
- Build a Power BI report for population-level analysis and a Streamlit calculator for demonstration.
- Document limitations and distinguish associations from causal or clinical claims.
 
## Workflow
 
```text
MySQL → Python extraction and EDA → Feature engineering → Feature selection
      → Classification and evaluation → Power BI → Streamlit → GitHub
```
 
## Dataset
 
| Item | Detail |
|---|---|
| Source | Public Framingham-style heart study dataset |
| Records analyzed | 3,656 complete records |
| Predictors initially considered | 15 demographic, clinical and lifestyle variables |
| Target | `TenYearCHD` (0 = no recorded CHD outcome, 1 = recorded CHD outcome) |
| Positive cases | 557 (15.24%) |
| Negative cases | 3,099 (84.76%) |
| Data checks | No missing values or duplicate rows in the analyzed extract |
 
The data include age, sex, education, smoking behavior, blood-pressure measurements and medication, cholesterol, BMI, glucose, diabetes and hypertension history.
 
**Dataset reference:** [Framingham Heart Study Dataset, Kaggle](https://www.kaggle.com/datasets/aasheesh200/framingham-heart-study-dataset). Consult the original source for usage terms and documentation.
 
## Exploration and preparation
 
I first queried the MySQL table to inspect the schema, count cases, compare outcome groups and audit missing values. In Python, I checked descriptive statistics, distributions, skewness, correlations and IQR-based outliers.
 
Two recurring signals were **age** and **systolic blood pressure**. Extreme cholesterol, glucose and blood-pressure values were retained for modeling rather than removed automatically, since unusual clinical measurements may carry information. Their plausibility was not independently verified against source records.
 
The target was imbalanced: a classifier predicting no CHD for everyone would already achieve **84.76% accuracy**. That made positive-class recall, precision, F1 and ROC-AUC more informative than accuracy alone.
 
I also explored threshold and derived features, including `high_bp`, `high_chol`, `obese`, `senior`, `heavy_smoker` and `pulse_pressure`. A reduced feature set selected with recursive feature elimination (RFE) preserved nearly the same test discrimination as the full-feature balanced logistic model.
 
## Models and results
 
The following figures were recorded on the **732-patient holdout test set**, which contained 112 positive cases. Metrics reflect the classification thresholds used in the experiments.
 
| Model | ROC-AUC | Recall | Precision | F1 |
|---|---:|---:|---:|---:|
| Logistic regression | 0.736 | 0.143 | 0.727 | 0.239 |
| Balanced logistic regression | 0.734 | 0.679 | 0.287 | 0.403 |
| **Balanced logistic regression + RFE (deployed)** | **0.733** | **0.670** | **0.287** | **0.402** |
| Linear SVM | 0.735 | 0.696 | 0.279 | 0.398 |
| Random forest | 0.711 | 0.268 | 0.411 | 0.324 |
| XGBoost | 0.694 | 0.500 | 0.284 | 0.363 |
 
Every model's ROC-AUC lands in a narrow 0.69–0.74 band regardless of algorithm, which indicates the ceiling here comes from the data rather than from any one classifier's capacity.
 
**Why deploy balanced logistic regression + RFE?** Linear SVM had the highest observed test ROC-AUC by a very small margin. The RFE logistic model was chosen because it used **10 instead of 15 predictors**, retained comparable discrimination and was easier to explain through coefficients. This is a practical model-selection tradeoff, not evidence of clinical readiness.
 
The reported five-fold cross-validation on the RFE model produced **mean ROC-AUC 0.734, standard deviation 0.017**. An important methodological limitation is that scaling was fitted before the cross-validation folds, so this estimate is not a fully leakage-free pipeline evaluation. Feature-set comparisons also used the holdout set, making those comparisons exploratory rather than an untouched final test.
 
### Selected inputs
 
`male`, `age`, `education`, `currentSmoker`, `cigsPerDay`, `BPMeds`, `prevalentHyp`, `totChol`, `sysBP`, `glucose`
 
## Findings
 
- **Age and systolic blood pressure** were among the clearest signals in correlation analysis and the fitted logistic model.
- **Smoking intensity** carried information beyond the current-smoker flag in the fitted model; that does not establish causation.
- **Class balancing changed the tradeoff:** standard logistic regression achieved high overall accuracy but identified only about 14% of positive cases, whereas the balanced version identified about 68% at the tested threshold, with more false positives.
- **More complex was not automatically better:** random forest and XGBoost had lower ROC-AUC on this particular evaluation than the balanced logistic model.
- **Feature selection simplified the calculator:** the 10-feature RFE version had nearly the same holdout ROC-AUC as the 15-feature balanced version.
 
These are associations and model behaviors within this dataset, not medical effect estimates or causal conclusions.
 
## Power BI dashboard
 
The report includes **six pages**:
 
1. **Executive Dashboard:** headline population and CHD metrics.
2. **Patient Risk Segmentation:** observed outcome distribution and model-defined risk bands.
3. **Risk Factor Analysis:** glucose, cholesterol, BMI and smoking comparisons.
4. **Machine Learning Performance:** ROC-AUC, recall, F1 and a model comparison table.
5. **Feature Importance:** logistic coefficient magnitudes and directions.
6. **Patient Explorer:** slicers and patient-level records with model scores.
 
**[View the dashboard gallery](powerbi/README.md)** · **[Download the Power BI report](powerbi/Executive%20Dashboard.pbix)**
 
## Streamlit app
 
The [live calculator](https://heart-disease-risk-predictor-zww3fcoutvxnj3tg8quswa.streamlit.app/) accepts the ten selected inputs and displays:
 
- A model-based 10-year CHD estimate and **Low (<10%)**, **Moderate (10–<20%)**, or **High (≥20%)** category.
- Cholesterol and glucose inputs in either mg/dL or mmol/L.
- A coefficient-based visualization of factors moving the model score.
- Illustrative *what-if* changes for smoking, systolic pressure and cholesterol.
- Warnings for inconsistent entries and values outside observed training ranges.
- An explanation of model performance and limitations.
 
**Probability note:** Because the model was trained with balanced class weights, the app applies a prior-odds adjustment using the dataset prevalence. This is an assumption-based adjustment, **not a validated calibration procedure**, though the band-level check described below is consistent with it. The displayed percentages should not be treated as clinically calibrated individual probabilities. The what-if outputs are model comparisons, not estimates of treatment effects.
 
## Technology
 
| Layer | Tools |
|---|---|
| Database and SQL analysis | MySQL |
| Data extraction and EDA | Python, pandas, NumPy, Matplotlib, Seaborn |
| Modeling and evaluation | scikit-learn, XGBoost |
| Reporting | Power BI |
| Web application | Streamlit |
| Version control and sharing | GitHub |
 
## Repository guide
 
```text
Heart-Disease-Risk-Predictor/
├── README.md
├── heart_disease_app.py
├── heart_disease_model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
├── sql/
│   └── heart-disease-schema.sql
├── powerbi/
│   ├── README.md
│   ├── Executive Dashboard.pbix
│   └── [dashboard screenshots]
└── notebooks/
    └── 01_data_extraction_and_eda.ipynb
```
 
The application artifacts (`.pkl`) are required for inference. The MySQL database is needed to rerun the extraction stage, but **not** to use the deployed calculator.
 
## Run it
 
**Option 1 — GitHub Codespaces (no setup required).** Click **Code → Codespaces → Create codespace on main** on this repository. A cloud environment builds automatically, installs every dependency, and launches the app in a live browser preview — nothing to install locally.
 
**Option 2 — Run locally:**
 
```bash
pip install -r requirements.txt
streamlit run heart_disease_app.py
```
 
Run these commands from the repository root in a Python environment compatible with the pinned dependencies. Model artifacts saved with joblib may not load across incompatible scikit-learn versions.
 
To reproduce the analysis, obtain the source dataset and configure a local MySQL database with the expected `heart disease` table. Do not commit database passwords or credentials.
 
## Limitations and next steps
 
- **Generalizability:** one public study dataset, with ages approximately 32–70; the model is not externally validated.
- **Discrimination:** ROC-AUC around 0.73 indicates useful but limited ranking ability, not diagnostic accuracy.
- **Calibration:** grouping patients by predicted risk band shows the observed CHD rate rising from 5.3% (Low) to 15.8% (Moderate) to 31.0% (High) — consistent with the prior-odds adjustment, though this is a band-level check rather than a full calibration curve.
- **Evaluation:** repeat feature selection and scaling within cross-validation folds, then evaluate once on a genuinely untouched test set.
- **Missing predictors:** family history, diet, physical activity and other health factors are not available.
- **Future engineering:** improve reproducibility with a single saved preprocessing-and-model pipeline; consider an API only if there is a concrete integration use case.
 
## Author
 
**Simbarashe Mupazviribwo**
BSc (Hons) Applied Statistics, Midlands State University
*Data Science · Machine Learning · Business Intelligence · Predictive Analytics*
 
---
 
*This project is for learning and portfolio demonstration only. It is not a medical device and should not guide clinical decisions.*
 
