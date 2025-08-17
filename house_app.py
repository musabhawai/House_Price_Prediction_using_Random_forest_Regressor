# Save as streamlit_house_price.py
import streamlit as st
import pickle
import numpy as np

# Load models
with open('rf_model.pkl', 'rb') as f:
    rf_model = pickle.load(f)

with open('kmeans_model.pkl', 'rb') as f:
    kmeans = pickle.load(f)

# Map cluster ID → centroid
cluster_centroids = {i: kmeans.cluster_centers_[i] for i in range(kmeans.n_clusters)}

location_names = {
    
    "Seattle":0,
    "Renton":1,
    "seattle":2, 
    "Redmond":3,
    "Auburn":4,
    "Sammamish":5,
    "Washington":6
}

#  location names


# Streamlit page
st.set_page_config(page_title="House Price Predictor", page_icon="🏠")
st.title("🏠 House Price Prediction")

# Input fields
Bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10)
SquareFeet = st.number_input("Square Feet", min_value=500, max_value=10000)
WaterFront = st.number_input("Water Front", min_value=0, max_value=1)
Grade = st.number_input("Grade", min_value=1, max_value=13)
LocationName = st.selectbox("Location",list(location_names.keys()))

# Predict button
if st.button("Predict Price"):
    cluster_id = location_names[LocationName]
    lat, long = cluster_centroids[cluster_id]
    
    features = [[Bedrooms,SquareFeet,WaterFront,Grade, lat, long]]
    price = rf_model.predict(features)[0]

    st.success(f"Predicted Price: ${price:,.2f}")
