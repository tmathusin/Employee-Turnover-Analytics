\
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import GradientBoostingClassifier
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split

st.set_page_config(page_title="Employee Turnover Risk", layout="wide")

st.title("Employee Turnover Risk Scorer")
st.write("Upload a CSV with the HR schema to get probability of turnover and zone-based recommendations.")

uploaded = st.file_uploader("Upload CSV", type=["csv"])
if uploaded is not None:
    df = pd.read_csv(uploaded)
    st.write("Preview:", df.head())

    if 'left' in df.columns:
        y = df['left'].astype(int)
        X = df.drop(columns=['left'])
    else:
        y = None
        X = df.copy()

    cat_cols = X.select_dtypes(include='object').columns.tolist()
    X_cat = pd.get_dummies(X[cat_cols], drop_first=True)
    X_all = pd.concat([X.drop(columns=cat_cols).reset_index(drop=True), X_cat.reset_index(drop=True)], axis=1)

    # If we have labels, train a quick model on-the-fly (demo only)
    if y is not None:
        X_train, X_test, y_train, y_test = train_test_split(X_all, y, test_size=0.2, stratify=y, random_state=123)
        sm = SMOTE(random_state=123)
        X_train_sm, y_train_sm = sm.fit_resample(X_train, y_train)
        scaler = StandardScaler(with_mean=False)
        X_train_sm_s = scaler.fit_transform(X_train_sm)
        X_all_s = scaler.transform(X_all)

        model = GradientBoostingClassifier(random_state=123)
        model.fit(X_train_sm_s, y_train_sm)
        proba = model.predict_proba(X_all_s)[:,1]
    else:
        st.warning("No 'left' column found. The demo app trains on uploaded labels if provided. For pure scoring, wire a persisted model.")
        proba = np.random.beta(2,5, size=len(X_all))  # placeholder demo

    def zone(p):
        if p < 0.20:
            return 'Safe (Green)'
        if p < 0.60:
            return 'Low (Yellow)'
        if p < 0.90:
            return 'Medium (Orange)'
        return 'High (Red)'

    out = df.copy()
    out['turnover_proba'] = proba
    out['risk_zone'] = out['turnover_proba'].apply(zone)

    st.subheader("Scored Output")
    st.dataframe(out)

    st.download_button("Download Scored CSV", out.to_csv(index=False), file_name="turnover_scored.csv", mime="text/csv")

st.markdown("""
**Note:** For production use, persist the trained model and the exact preprocessing pipeline.
""")
