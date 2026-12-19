"""Heart Disease Risk Predictor (Streamlit).

Run with:  streamlit run heart_disease_app.py

Expects these files in the same folder as this script:
    heart_disease_model.pkl   the trained LogisticRegression
    scaler.pkl                the StandardScaler fitted on the training data
    features.pkl              the list of feature names, in training order

The form is built from features.pkl, so if you retrain with a different
feature list (for example without "education") the form follows it.
"""
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Heart Disease Risk Predictor",
    page_icon="❤️",
    layout="wide",
)

# ------------------------------------------------------------------ settings
APP_DIR = Path(__file__).resolve().parent

BASE_RATE = 0.1524      # share of CHD cases in the training data (557 of 3,656)
BALANCED_MODEL = True   # the saved model used class_weight="balanced"; see correct_prior()
BANDS = (0.10, 0.20)    # Low below 10 %, Moderate 10-20 %, High 20 % and above

CHOL_MGDL_PER_MMOL = 38.67
GLUC_MGDL_PER_MMOL = 18.016

GREEN, AMBER, RED = "#3d7a4f", "#c98a1b", "#b5412f"

DISPLAY_ORDER = [
    "male", "age", "education", "currentSmoker", "cigsPerDay", "BPMeds",
    "prevalentStroke", "prevalentHyp", "diabetes", "totChol", "sysBP",
    "diaBP", "BMI", "heartRate", "glucose",
]

SHORT_NAMES = {
    "male": "Sex (male)", "age": "Age", "education": "Education level",
    "currentSmoker": "Current smoker", "cigsPerDay": "Cigarettes per day",
    "BPMeds": "BP medication", "prevalentStroke": "Previous stroke",
    "prevalentHyp": "Hypertension", "diabetes": "Diabetes",
    "totChol": "Total cholesterol", "sysBP": "Systolic BP",
    "diaBP": "Diastolic BP", "BMI": "BMI", "heartRate": "Heart rate",
    "glucose": "Glucose",
}

BINARY_QUESTIONS = {
    "currentSmoker": "Current smoker?",
    "BPMeds": "Taking blood pressure medication?",
    "prevalentStroke": "Ever had a stroke?",
    "prevalentHyp": "Diagnosed with hypertension?",
    "diabetes": "Diagnosed with diabetes?",
}

# lo/hi = limits of the form, default = starting value, train = range seen in training.
# unit marks cholesterol/glucose, which the model needs in mg/dL.
NUMERIC = {
    "age": dict(label="Age (years)", lo=20, hi=100, default=49, train=(32, 70)),
    "cigsPerDay": dict(label="Cigarettes per day", lo=0, hi=70, default=10, train=(0, 70)),
    "totChol": dict(label="Total cholesterol", lo=100, hi=600, default=234, train=(113, 600), unit="chol"),
    "sysBP": dict(label="Systolic blood pressure (mmHg)", lo=80, hi=300, default=128, train=(83.5, 295)),
    "diaBP": dict(label="Diastolic blood pressure (mmHg)", lo=40, hi=150, default=82, train=(48, 143)),
    "BMI": dict(label="BMI (kg/m²)", lo=15.0, hi=60.0, default=25.4, train=(15.5, 56.8)),
    "heartRate": dict(label="Resting heart rate (beats per minute)", lo=40, hi=150, default=75, train=(44, 143)),
    "glucose": dict(label="Glucose", lo=40, hi=400, default=78, train=(40, 394), unit="gluc"),
}


# ------------------------------------------------------------------- loading
@st.cache_resource
def load_artifacts():
    model = joblib.load(APP_DIR / "heart_disease_model.pkl")
    scaler = joblib.load(APP_DIR / "scaler.pkl")
    features = list(joblib.load(APP_DIR / "features.pkl"))
    return model, scaler, features


try:
    model, scaler, FEATURES = load_artifacts()
except FileNotFoundError as err:
    st.error(
        f"Missing file: {Path(err.filename).name}. Put heart_disease_model.pkl, "
        "scaler.pkl and features.pkl in the same folder as this app, then reload."
    )
    st.stop()

unsupported = [f for f in FEATURES if f not in DISPLAY_ORDER]
if unsupported:
    st.error(
        "The saved model uses inputs this form does not know how to ask for: "
        + ", ".join(unsupported)
        + ". Either retrain on the original columns or add them to the form."
    )
    st.stop()


# --------------------------------------------------------------- calculations
def correct_prior(p, base_rate=BASE_RATE):
    """Turn a class-weight-balanced probability back into a real-world one.

    Balanced weights make the model act as if CHD were as common as no CHD
    (50/50). Multiplying the odds by base_rate / (1 - base_rate) restores the
    dataset's real 15 % rate. Rankings are unchanged; only the scale moves.
    """
    p = min(max(p, 1e-9), 1 - 1e-9)
    odds = p / (1 - p) * base_rate / (1 - base_rate)
    return odds / (1 + odds)


def predict(values):
    row = pd.DataFrame([[values[f] for f in FEATURES]], columns=FEATURES)
    scaled = scaler.transform(row)
    p = float(model.predict_proba(scaled)[0, 1])
    if BALANCED_MODEL:
        p = correct_prior(p)
    contributions = model.coef_[0] * scaled[0]
    return p, contributions.tolist()


def risk_band(p):
    if p < BANDS[0]:
        return "Low", GREEN
    if p < BANDS[1]:
        return "Moderate", AMBER
    return "High", RED


# --------------------------------------------------------------------- inputs
def number_field(col, units):
    spec = NUMERIC[col]
    kind = spec.get("unit")
    label, lo, hi, default = spec["label"], spec["lo"], spec["hi"], spec["default"]

    if kind and units == "mmol/L":
        factor = CHOL_MGDL_PER_MMOL if kind == "chol" else GLUC_MGDL_PER_MMOL
        value = st.number_input(
            f"{label} (mmol/L)",
            min_value=round(lo / factor, 1),
            max_value=round(hi / factor, 1),
            value=round(default / factor, 1),
            step=0.1, format="%.1f", key=f"{col}_mmol",
        )
        return float(value) * factor

    if kind:
        label += " (mg/dL)"
    if isinstance(default, float):
        return float(st.number_input(
            label, min_value=float(lo), max_value=float(hi),
            value=float(default), step=0.1, format="%.1f", key=col,
        ))
    return float(st.number_input(
        label, min_value=int(lo), max_value=int(hi),
        value=int(default), step=1, key=col,
    ))


def collect_inputs(units):
    values = {}
    shown = [c for c in DISPLAY_ORDER if c in FEATURES]
    columns = st.columns(3)
    for i, col in enumerate(shown):
        with columns[i % 3]:
            if col == "male":
                choice = st.radio("Sex", ["Female", "Male"], horizontal=True, key=col)
                values[col] = 1 if choice == "Male" else 0
            elif col == "education":
                values[col] = st.selectbox(
                    "Education level", [1, 2, 3, 4], index=1, key=col,
                    help="Coded 1 (lowest) to 4 (highest), as in the training data.",
                )
            elif col in BINARY_QUESTIONS:
                choice = st.radio(BINARY_QUESTIONS[col], ["No", "Yes"], horizontal=True, key=col)
                values[col] = 1 if choice == "Yes" else 0
            elif col == "cigsPerDay" and values.get("currentSmoker") == 0:
                st.number_input(
                    "Cigarettes per day", min_value=0, max_value=70, value=0,
                    step=1, disabled=True, key="cigs_off",
                    help="Turned off because you answered No to current smoker.",
                )
                values[col] = 0.0
            else:
                values[col] = number_field(col, units)
    return values


def check_inputs(values):
    notes = []
    for col, spec in NUMERIC.items():
        if col not in values:
            continue
        lo, hi = spec["train"]
        if not lo <= values[col] <= hi:
            unit = " mg/dL" if spec.get("unit") else ""
            name = spec["label"].split(" (")[0]
            notes.append(
                f"{name} is outside the range the model learned from ({lo:g} to {hi:g}{unit}). "
                "Treat the estimate with extra caution."
            )
    if values.get("currentSmoker") == 1 and values.get("cigsPerDay") == 0:
        notes.append("You answered Yes to current smoker but entered 0 cigarettes per day.")
    if "diaBP" in values and "sysBP" in values and values["diaBP"] >= values["sysBP"]:
        notes.append("Diastolic pressure should be lower than systolic pressure. Check both values.")
    if values.get("prevalentHyp") == 0 and values.get("sysBP", 0) >= 160:
        notes.append("Systolic pressure is 160 or higher but hypertension is set to No. Check both entries.")
    return notes


# -------------------------------------------------------------------- results
def scale_bar(p):
    top = 0.40
    pos = min(p / top, 1.0) * 100
    b1, b2 = BANDS[0] / top * 100, BANDS[1] / top * 100
    return (
        f'<div style="position:relative;height:10px;border-radius:5px;margin:18px 0 6px;'
        f'background:linear-gradient(to right,{GREEN} 0%,{GREEN} {b1}%,{AMBER} {b1}%,'
        f'{AMBER} {b2}%,{RED} {b2}%,{RED} 100%);">'
        f'<div style="position:absolute;left:calc({pos}% - 2px);top:-5px;width:4px;'
        f'height:20px;border-radius:2px;background:currentColor;"></div></div>'
        f'<div style="display:flex;justify-content:space-between;font-size:0.8rem;opacity:0.7;">'
        f'<span>0%</span><span>{BANDS[0]*100:.0f}%</span><span>{BANDS[1]*100:.0f}%</span><span>40% or more</span></div>'
    )


def show_result(res):
    p = res["p"]
    label, color = risk_band(p)
    st.markdown(
        f'<div style="border-left:8px solid {color};border-radius:8px;padding:1rem 1.4rem;'
        f'background:{color}1f;">'
        f'<div style="font-size:0.95rem;opacity:0.8;">Estimated chance of coronary heart disease within 10 years</div>'
        f'<div style="font-size:3.2rem;font-weight:700;line-height:1.15;color:{color};">{p * 100:.1f}%</div>'
        f'<div style="font-size:1.15rem;font-weight:600;">{label} risk</div>'
        f'{scale_bar(p)}</div>',
        unsafe_allow_html=True,
    )
    st.caption(
        f"About {BASE_RATE * 100:.0f}% of the people in the training data developed CHD within 10 years. "
        f"This estimate is {p / BASE_RATE:.1f} times that average."
    )

    left, right = st.columns([1, 1])
    with left:
        st.markdown("#### What moved your estimate")
        contributions = pd.Series(
            res["contributions"], index=[SHORT_NAMES[f] for f in FEATURES]
        ).sort_values()
        fig, ax = plt.subplots(figsize=(6, 0.4 * len(contributions) + 1))
        ax.barh(contributions.index, contributions.values,
                color=[RED if v > 0 else GREEN for v in contributions.values])
        ax.axvline(0, color="#666666", lw=0.8)
        ax.set_xlabel("Lowers the estimate  ←   compared with an average person   →  Raises it")
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)
    with right:
        st.markdown("#### If one thing were different")
        rows = what_if_rows(res["values"], p)
        if rows:
            st.dataframe(pd.DataFrame(rows), hide_index=True)
            st.caption(
                "Shows how this model's estimate changes when only that input changes. "
                "It reflects patterns in the data, not what a treatment would do for you."
            )
        else:
            st.write("No single change would apply to the values you entered.")


def what_if_rows(values, p):
    scenarios = []
    if values.get("cigsPerDay", 0) > 0 or values.get("currentSmoker") == 1:
        changed = dict(values)
        if "cigsPerDay" in changed:
            changed["cigsPerDay"] = 0.0
        if "currentSmoker" in changed:
            changed["currentSmoker"] = 0
        scenarios.append(("Not smoking", changed))
    if "sysBP" in values and values["sysBP"] >= 120:
        scenarios.append(("Systolic pressure 10 mmHg lower", {**values, "sysBP": values["sysBP"] - 10}))
    if "totChol" in values and values["totChol"] >= 200:
        scenarios.append(("Cholesterol 20 mg/dL lower", {**values, "totChol": values["totChol"] - 20}))
    rows = []
    for name, changed in scenarios:
        new_p, _ = predict(changed)
        rows.append({
            "Change": name,
            "New estimate": f"{new_p * 100:.1f}%",
            "Difference": f"{(new_p - p) * 100:+.1f} points",
        })
    return rows


# ------------------------------------------------------------------------ page
st.title("❤️ Heart Disease Risk Predictor")
st.write(
    "Estimate the 10-year risk of coronary heart disease (CHD) from a few routine "
    "measurements, using a machine learning model trained on the Framingham-style heart study data."
)

with st.sidebar:
    st.header("Settings")
    units = st.radio(
        "Cholesterol and glucose units", ["mg/dL", "mmol/L"],
        help="Pick the units on your lab report. The app converts them for the model.",
    )
    st.caption(
        "This is an educational tool, not a medical device. It cannot diagnose "
        "heart disease. Talk to a doctor or nurse about your own risk."
    )

tab_calc, tab_about = st.tabs(["Risk calculator", "About the model"])

with tab_calc:
    st.subheader("Your details")
    values = collect_inputs(units)
    for note in check_inputs(values):
        st.warning(note)

    if st.button("Predict my 10-year risk", type="primary"):
        p, contributions = predict(values)
        st.session_state["result"] = {
            "values": dict(values), "p": p, "contributions": contributions,
        }

    result = st.session_state.get("result")
    if result is None:
        st.info("Fill in your details, then choose Predict my 10-year risk.")
    elif result["values"] != values:
        st.info("Your details changed. Choose Predict my 10-year risk to update the estimate.")
    else:
        show_result(result)

with tab_about:
    st.subheader("How the model works")
    st.markdown(
        f"""
- **Data:** {3656:,} people with complete records from a Framingham-style heart study. About 15% developed CHD within 10 years.
- **Model:** logistic regression on {len(FEATURES)} inputs: {", ".join(SHORT_NAMES[f].lower().replace("bp", "BP") for f in FEATURES)}.
- **Accuracy:** ROC-AUC of about 0.73 (cross-validated 0.73, give or take 0.02). That is a moderate ability to tell higher-risk people from lower-risk ones, not a precise prediction.
- **Percentages:** the model was trained with balanced class weights so it would catch more real cases. That ranks people well but inflates raw probabilities, so the app rescales them to the dataset's real 15% rate.
- **Risk bands:** Low is under {BANDS[0]*100:.0f}%, Moderate is {BANDS[0]*100:.0f}% to {BANDS[1]*100:.0f}%, High is {BANDS[1]*100:.0f}% or more.
- **Limits:** trained on ages 32 to 70 only. A low estimate is not a guarantee, and a high one is not a diagnosis. The model does not know about family history, diet, exercise or kidney disease.
"""
    )
    st.subheader("Models compared")
    st.dataframe(
        pd.DataFrame({
            "Model": ["Logistic regression", "Balanced logistic regression",
                      "Balanced logistic regression + RFE (this app)", "Linear SVM",
                      "Random forest", "XGBoost"],
            "ROC-AUC": ["—", "0.734", "0.733", "0.735", "0.711", "0.694"],
            "Recall": ["0.14", "0.68", "0.67", "0.70", "0.27", "0.50"],
            "Precision": ["0.73", "0.29", "0.29", "0.28", "0.41", "0.28"],
        }),
        hide_index=True,
    )
    st.caption(
        "Test-set results at each model's default cutoff. Recall is the share of "
        "real CHD cases the model flagged. The simpler logistic regression was kept "
        "because the other models were no better at ranking people."
    )