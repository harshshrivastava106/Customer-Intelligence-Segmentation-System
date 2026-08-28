# Customer Intelligence Segmentation System

## About the Project

This project is based on customer segmentation using K-Means clustering. The aim is to group customers based on their income, spending and purchasing behaviour.

I also created a Streamlit application where customer details can be entered and the model predicts which customer segment they belong to. The application also shows the characteristics of the segment and a suitable business recommendation.

## Features Used

The model uses the following features:

- Age
- Income
- Total Spending
- Number of Web Purchases
- Number of Store Purchases
- Number of Web Visits per Month
- Recency

## Customer Segments

The model divides customers into six segments:

1. Senior Low Spenders
2. Premium High-Value Customers
3. Budget Customers
4. Affluent Loyal Customers
5. Inactive Customers
6. Regular Active Customers

Each segment has different customer characteristics and business recommendations.

## How It Works

The customer data is first scaled using the saved scaler. The trained K-Means model is then used to predict the customer segment.

The Streamlit application takes customer information as input and displays the predicted segment along with its characteristics and recommendation.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- K-Means Clustering
- Joblib
- Streamlit
- Jupyter Notebook

## Project Structure

Customer-Intelligence-Segmentation-System/

- App.py
- Customer_segmentation_analysis.ipynb
- kmeans_model.pkl
- scaler.pkl
- requirements.txt
- README.md

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
