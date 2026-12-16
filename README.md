# ❤️ Heart Disease Risk Predictor

What if you could estimate your 10-year odds of developing coronary heart disease from a handful of numbers you already know — your age, blood pressure, cholesterol, whether you smoke? That's what this project does: it turns a public clinical dataset into a working risk calculator, and shows its reasoning along the way.

It's also a tour through a full data science stack: a MySQL database, a round of model comparisons, a Power BI dashboard, and a Streamlit app you can actually click around in.

## 🌐 Try it

**[heart-disease-risk-predictor.streamlit.app](https://heart-disease-risk-predictor-zww3fcoutvxnj3tg8quswa.streamlit.app/)**

Enter a few numbers, and it gives you a percentage, a risk band, and a plain-language explanation of what pushed your number up or down.

> ⚠️ **This is a portfolio project, not a medical device.** It's built on one research dataset and hasn't been clinically validated. If you're genuinely worried about your heart health, talk to a doctor — not a Streamlit app.

## The problem

Heart disease is still one of the biggest killers worldwide, and a lot of the damage is preventable if it's caught early. Doctors already collect the ingredients for a good risk estimate — age, blood pressure, cholesterol, glucose, smoking habits — almost every time a patient walks in. The question is how to turn those routine numbers into a risk estimate that's both accurate and explainable enough for someone to actually trust and act on.

## What I set out to do

- Dig into which factors actually drive heart disease risk, rather than assuming.
- Compare several machine learning algorithms honestly, instead of picking the fanciest one.
- Trim the feature list down to what matters, without quietly losing accuracy.
- Package the result two ways: a Power BI dashboard for exploring the data, and a Streamlit app for getting a personal estimate.
- Be upfront about what the model can't do.

## The pipeline

```
MySQL  →  Cleaning  →  EDA  →  Feature engineering  →  Feature selection (RFE)
       →  Model comparison  →  Cross-validation  →  Power BI  →  Streamlit
```

## The data

| | |
|---|---|
| Records | 3,656 patients, no missing values, no duplicates |
| Features | 15 clinical and lifestyle variables |
| Target | `TenYearCHD` — did this person develop CHD within 10 years? |
| Prevalence | 557 positive cases (15.24%), 3,099 negative |

The inputs are things a clinic already measures: age, sex, smoking status and intensity, blood pressure, cholesterol, glucose, BMI, diabetes status and hypertension status.

## What the exploration turned up

Nothing was missing, nothing was duplicated, but the classes were seriously lopsided — only 1 in 7 patients was a positive case, which shapes almost every modelling decision that follows. A few things stood out early:

- **Age and systolic blood pressure** had, by far, the strongest relationship with the outcome.
- Some values looked extreme at first glance — cholesterol of 600, systolic pressure near 300 — but they're clinically plausible, and almost always belong to the patients the model most needs to learn from. They stayed in.

## The model lineup

I didn't assume the fanciest algorithm would win. Six contenders went through the same test:

| Model | ROC-AUC | Recall | Precision |
|---|---|---|---|
| Logistic regression | 0.73* | 0.143 | 0.727 |
| Balanced logistic regression | 0.734 | 0.679 | 0.287 |
| **Balanced logistic regression + RFE** ← used in the app | **0.733** | **0.670** | **0.287** |
| Linear SVM | 0.735 | 0.696 | 0.279 |
| Random forest | 0.711 | 0.268 | 0.411 |
| XGBoost | 0.694 | 0.500 | 0.284 |

*_fill in from `roc_auc_score(y_test, lr.predict_proba(X_test_scaled)[:, 1])` — expect ~0.73_

Five-fold cross-validation backed this up: a mean ROC-AUC of **0.734 (± 0.017)**, right in line with the test numbers. Nothing here was a lucky split.

**Why the simplest model won.** The linear SVM technically edged ahead, but by less than the noise in a 112-case test set. Random forest and XGBoost, despite the extra machinery, actually finished lower. So I went with balanced logistic regression plus recursive feature elimination: it ties the best score, uses fewer variables, and — crucially for an app meant to explain itself — gives probabilities and coefficients a person can actually reason about.

## What actually drives the risk

1. **Age is the dominant factor.** Each additional year raises the modelled odds of CHD by roughly 7%, all else equal.
2. **Blood pressure is next.** Systolic pressure alone carries most of the signal that diastolic pressure also has — so one number does most of the work.
3. **Cholesterol and glucose matter, but modestly.** They nudge the risk rather than drive it.
4. **How much you smoke beats whether you smoke.** Cigarettes-per-day turned out more informative than a plain yes/no smoker flag — intensity, not status.
5. **Complexity didn't pay off.** Random forest and XGBoost, with all their flexibility, couldn't beat a straight line through the data. That's a real finding about this dataset, not a failure of those algorithms.

These are patterns in this dataset, not proven causes — worth saying plainly, since it's easy to slide from "associated with" to "causes."

## Power BI dashboard

A five-page dashboard for exploring the data itself, separate from the Streamlit app:

- **Executive summary** — prevalence, risk segmentation, age and blood pressure at a glance.
- **Risk factor deep-dive** — glucose, cholesterol, BMI and smoking, each broken down by outcome.
- **Model performance** — ROC-AUC, recall, F1, side by side across all six models.
- **Feature importance** — which inputs move the needle, and in which direction.
- **Patient explorer** — filter by gender, smoking, hypertension and diabetes, and watch the numbers update live.

## The Streamlit app

- Takes 10 inputs and returns a 10-year risk estimate as a percentage, plus a Low / Moderate / High band.
- Accepts cholesterol and glucose in either mg/dL or mmol/L.
- Shows exactly which inputs pushed your estimate up or down, using the model's own coefficients — no black box.
- Runs quick "what if" scenarios: no smoking, lower systolic pressure, lower cholesterol.
- Flags values outside what the model was trained on, and catches contradictory entries (like "no hypertension" alongside a systolic reading of 180).

## Built with

**Storage:** MySQL · **Analysis:** Python, pandas, NumPy · **Modelling:** scikit-learn, XGBoost · **Visualization:** Matplotlib, Seaborn, Power BI · **Deployment:** Streamlit, GitHub

## Project structure

```
heart-disease-risk-predictor/
├── heart_disease_app.py
├── heart_disease_model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
├── README.md
├── powerbi/
├── screenshots/
└── data/
```

## Where it falls short

- Trained on one study population, mostly ages 32–70 — it's guessing outside that range, not predicting.
- An ROC-AUC near 0.73 means a moderate ability to rank higher-risk against lower-risk people. It's not a precision instrument, and a "Low" result isn't a guarantee of anything.
- The test set got used more than once while comparing models and features, so its numbers run slightly optimistic — the cross-validated figure is the one to trust.
- No family history, diet, exercise, or kidney disease in the picture. Real risk has more inputs than this dataset captures.

## What's next

- A calibration check — does a "70% risk" prediction actually happen 70% of the time?
- Retraining on a cleaner 9-feature set, dropping `education`, which added bias without adding accuracy.
- An API endpoint, so other tools could call the model directly.
- A mobile-friendlier layout.

## Run it yourself

```bash
pip install -r requirements.txt
streamlit run heart_disease_app.py
```

The versions in `requirements.txt` match what the model was trained with — a different scikit-learn version may refuse to load the saved pickle.

## Data source

Public Framingham-style heart study dataset — _link here_.

---

**Simbarashe Mupazviribwo**
BSc (Hons) Applied Statistics, Midlands State University
Data Science · Machine Learning · Business Intelligence · Predictive Analytics

*Educational and portfolio project. Not a medical device — don't use it to make real health decisions.*
