import streamlit as st
import pandas as pd
import pickle
import numpy as np

# 1. Load the trained model
model = pickle.load(open('house_model.pkl', 'rb'))

# 2. Set up the UI Title
st.title("🏡 House Price Predictor")
st.write("Enter the details below to estimate the house price.")

# 3. Create Input Fields (Matching your features)
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Average Area Income", value=60000)
    house_age = st.number_input("Average House Age", value=5)
    rooms = st.number_input("Number of Rooms", value=7)

with col2:
    bedrooms = st.number_input("Number of Bedrooms", value=3)
    population = st.number_input("Area Population", value=30000)

# 4. Predict Button
if st.button("Predict Price"):
    # Arrange inputs into the format the model expects
    features = np.array([[income, house_age, rooms, bedrooms, population]])
    prediction = model.predict(features)
    
    # Display Result
    st.success(f"The estimated price is: ${prediction[0]:,.2f}")