import streamlit as st
import joblib
import numpy as np
from sklearn.datasets import load_iris

model = joblib.load("iris_decision_tree_model.pkl")
iris = load_iris()

st.title("🌸 Iris Flower Classifier")
st.write("Enter flower measurements to predict its species:")

sl = st.number_input("Sepal length (cm)", 0.0, 10.0, 5.0)
sw = st.number_input("Sepal width (cm)", 0.0, 10.0, 3.5)
pl = st.number_input("Petal length (cm)", 0.0, 10.0, 1.4)
pw = st.number_input("Petal width (cm)", 0.0, 10.0, 0.2)

if st.button("Predict"):
    prediction = model.predict([[sl, sw, pl, pw]])[0]
    st.success(f"The predicted species is **{iris.target_names[prediction].capitalize()}** 🌼")
