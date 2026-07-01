
import streamlit as st
import pandas as pd
import pickle

# -------------------------
# LOAD MODEL
# -------------------------
model = pickle.load(open("best_model.pkl", "rb"))

# -------------------------
# PAGE SETTINGS
# -------------------------
st.set_page_config(
    page_title="Autism Prediction System",
    page_icon="🧠"
)

st.title("🧠 Autism Prediction System")
st.write("Fill all details and click Predict")

# -------------------------
# AQ SCORES
# -------------------------
A1_Score = st.selectbox("A1 Score", [0,1])
A2_Score = st.selectbox("A2 Score", [0,1])
A3_Score = st.selectbox("A3 Score", [0,1])
A4_Score = st.selectbox("A4 Score", [0,1])
A5_Score = st.selectbox("A5 Score", [0,1])
A6_Score = st.selectbox("A6 Score", [0,1])
A7_Score = st.selectbox("A7 Score", [0,1])
A8_Score = st.selectbox("A8 Score", [0,1])
A9_Score = st.selectbox("A9 Score", [0,1])
A10_Score = st.selectbox("A10 Score", [0,1])

# -------------------------
# AGE
# -------------------------
age = st.number_input(
    "Age",
    min_value=1,
    max_value=100,
    value=18
)

# -------------------------
# GENDER
# -------------------------
gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

gender = 1 if gender == "Male" else 0

# -------------------------
# ETHNICITY
# -------------------------
ethnicity = st.number_input(
    "Ethnicity (Encoded Value)",
    min_value=0,
    value=0
)

# -------------------------
# JAUNDICE
# -------------------------
jaundice = st.selectbox(
    "Jaundice",
    ["No", "Yes"]
)

jaundice = 1 if jaundice == "Yes" else 0

# -------------------------
# AUTISM FAMILY HISTORY
# -------------------------
austim = st.selectbox(
    "Family Member with Autism",
    ["No", "Yes"]
)

austim = 1 if austim == "Yes" else 0

# -------------------------
# COUNTRY
# -------------------------
contry_of_res = st.number_input(
    "Country (Encoded Value)",
    min_value=0,
    value=0
)

# -------------------------
# APP USED BEFORE
# -------------------------
used_app_before = st.selectbox(
    "Used App Before",
    ["No", "Yes"]
)

used_app_before = 1 if used_app_before == "Yes" else 0

# -------------------------
# SCREENING SCORE
# -------------------------
result = st.number_input(
    "Screening Score",
    min_value=0,
    max_value=10,
    value=5
)

# -------------------------
# RELATION
# -------------------------
relation = st.number_input(
    "Relation (Encoded Value)",
    min_value=0,
    value=0
)

# -------------------------
# PREDICT BUTTON
# -------------------------
if st.button("Predict"):

    input_data = pd.DataFrame([[
        A1_Score,
        A2_Score,
        A3_Score,
        A4_Score,
        A5_Score,
        A6_Score,
        A7_Score,
        A8_Score,
        A9_Score,
        A10_Score,
        age,
        gender,
        ethnicity,
        jaundice,
        austim,
        contry_of_res,
        used_app_before,
        result,
        relation
    ]], columns=[
        'A1_Score',
        'A2_Score',
        'A3_Score',
        'A4_Score',
        'A5_Score',
        'A6_Score',
        'A7_Score',
        'A8_Score',
        'A9_Score',
        'A10_Score',
        'age',
        'gender',
        'ethnicity',
        'jaundice',
        'austim',
        'contry_of_res',
        'used_app_before',
        'result',
        'relation'
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠ Autism Traits Detected")
    else:
        st.success("✅ No Autism Traits Detected")
