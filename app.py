
import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("Titanic_model.pkl")

# Application title
st.title("🚢 Titanic Survival Prediction")

st.write("Enter passenger details to predict survival.")

st.divider()

# User inputs
pclass = st.selectbox("Passenger Class", [1, 2, 3])

sex = st.selectbox("Gender", ["male", "female"])

age = st.number_input("Age", min_value=0.0, max_value=100.0, value=25.0)

sibsp = st.number_input("Siblings/Spouses", min_value=0, max_value=10, value=0)

parch = st.number_input("Parents/Children", min_value=0, max_value=10, value=0)

fare = st.number_input("Ticket Fare", min_value=0.0, value=30.0)

embarked = st.selectbox("Embarked", ["S", "C", "Q"])

st.divider()

# Prediction button
if st.button("Predict Survival"):

    # One-hot encoding
    sex_male = 1 if sex == "male" else 0
    embarked_Q = 1 if embarked == "Q" else 0
    embarked_S = 1 if embarked == "S" else 0

    # Create input data
    input_data = pd.DataFrame([{
        "Pclass": pclass,
        "Age": age,
        "SibSp": sibsp,
        "Parch": parch,
        "Fare": fare,
        "Embarked_Q": embarked_Q,
        "Embarked_S": embarked_S,
        "Sex_male": sex_male
    }])

    try:
        # Automatically arrange columns in training order
        input_data = input_data[model.feature_names_in_]

        # Prediction
        prediction = model.predict(input_data)

        st.subheader("Prediction Result")

        if prediction[0] == 1:
            st.success("🎉 Passenger Survived!")
        else:
            st.error("Passenger Did Not Survive!")

        # Probability
        if hasattr(model, "predict_proba"):

            probabilities = model.predict_proba(input_data)[0]

            survival_probability = probabilities[
                list(model.classes_).index(1)
            ]

            st.write("Survival Probability")

            st.progress(float(survival_probability))

            st.write(f"{survival_probability * 100:.2f}%")

    except Exception as e:
        st.error(f"Prediction Error: {e}")
