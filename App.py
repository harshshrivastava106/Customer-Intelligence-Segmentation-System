import streamlit as st
import pandas as pd
import joblib

# Load models
kmeans = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")

st.title("Customer Segmentation App")
st.write("Enter customer details to predict the segment.")

# User Inputs
age = st.number_input("Age", min_value=18, max_value=100, value=35)
income = st.number_input("Income", min_value=0, max_value=200000, value=50000)
total_spending = st.number_input("Total Spending", min_value=0, max_value=500, value=100)
num_web_purchases = st.number_input("Number of Web Purchases", min_value=0, max_value=100, value=10)
num_store_purchases = st.number_input("Number of Store Purchases", min_value=0, max_value=100, value=10)
num_web_visits = st.number_input("Number of Web Visits per Month", min_value=0, max_value=50, value=3)
recency = st.number_input("Recency (Days since last purchase)", min_value=0, max_value=365, value=30)

# Create DataFrame
input_data = pd.DataFrame({
    "age": [age],
    "Income": [income],
    "Total_Spending": [total_spending],
    "NumWebPurchases": [num_web_purchases],
    "NumStorePurchases": [num_store_purchases],
    "NumWebVisitsMonth": [num_web_visits],
    "Recency": [recency]
})

# Make sure column order matches training
input_data = input_data[scaler.feature_names_in_]

# Scale
input_scaled = scaler.transform(input_data)

# Predict
if st.button("Predict Segment"):

    cluster = kmeans.predict(input_scaled)[0]

    segment_details = {

    0: {
        "name": "Senior Low Spenders",
        "description": "Older customers with moderate income but low spending and fewer purchases.",
        "recommendation": "Offer senior-friendly discounts, loyalty rewards, and personalised product recommendations."
    },

    1: {
        "name": "Premium High-Value Customers",
        "description": "Customers with the highest income, highest spending, and frequent purchases.",
        "recommendation": "Provide VIP memberships, exclusive offers, premium services, and early access to new products."
    },

    2: {
        "name": "Budget Customers",
        "description": "Customers with the lowest income and lowest spending who are highly price-sensitive.",
        "recommendation": "Target them with discounts, value-for-money products, and promotional campaigns."
    },

    3: {
        "name": "Affluent Loyal Customers",
        "description": "High-income customers with consistently high spending and strong purchasing behaviour.",
        "recommendation": "Reward their loyalty with premium benefits, exclusive discounts, and personalized offers."
    },

    4: {
        "name": "Inactive Customers",
        "description": "Customers who have not purchased recently and show low spending activity.",
        "recommendation": "Launch win-back campaigns, personalised reminders, and special discount offers to re-engage them."
    },

    5: {
        "name": "Regular Active Customers",
        "description": "Customers with good income, good spending, and active online and store purchases.",
        "recommendation": "Maintain engagement through seasonal promotions, reward points, and cross-selling opportunities."
    }

}

    info = segment_details[cluster]

    st.success(f"Predicted Segment: {info['name']}")

    st.subheader("Customer Characteristics")

    st.write(info["description"])

    st.subheader("Business Recommendation")

    st.info(info["recommendation"])