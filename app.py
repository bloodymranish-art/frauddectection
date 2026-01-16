import streamlit as st
import pandas as pd
import joblib

model = joblib.load("frauddetection.pkl")

st.title("Fraud Detection ka Pata Lagayein")
st.markdown("Kripya apni details fill karein aur **Predict** button dabayein")
st.divider()

transaction_type = st.selectbox(
    "Transaction Type",
    ["PAYMENT", "TRANSFER", "CASH_OUT", "DEPOSIT"]
)

amount = st.number_input("Amount", min_value=0.0)
oldbalanceOrg = st.number_input("Old Balance (Origin)", min_value=0.0, value=1000.0)
newbalanceOrig = st.number_input("New Balance (Origin)", min_value=0.0, value=1000.0)
oldbalanceDest = st.number_input("Old Balance (Destination)", min_value=0.0, value=1000.0)
newbalanceDest = st.number_input("New Balance (Destination)", min_value=0.0, value=1000.0)

if st.button("Predict"):
    input_data = pd.DataFrame([{
        "type": transaction_type,
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }])

    prediction = model.predict(input_data)[0]

    st.subheader(f"Prediction: {int(prediction)}")

    if prediction == 1:
        st.error(" Apka chutiya kat gaya  h janab.")
    else:
        st.success(" Bach gaye janab.")
