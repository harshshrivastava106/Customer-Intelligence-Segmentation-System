# Customer-Intelligence-Segmentation-System

## Project Overview

This project uses K-Means clustering to segment customers based on demographic and purchasing behaviour.

An interactive Streamlit application was developed to allow users to enter customer information and predict the corresponding customer segment.

## Features

* Customer segmentation using K-Means clustering
* Feature scaling using a trained scaler
* Interactive Streamlit web application
* Customer segment descriptions
* Business recommendations for each segment

## Input Features

The application uses:

* Age
* Income
* Total Spending
* Number of Web Purchases
* Number of Store Purchases
* Number of Web Visits per Month
* Recency

## Customer Segments

The application identifies six customer segments:

1. Senior Low Spenders
2. Premium High-Value Customers
3. Budget Customers
4. Affluent Loyal Customers
5. Inactive Customers
6. Regular Active Customers

For each predicted segment, the application provides customer characteristics and a corresponding business recommendation.

## Technologies Used

* Python
* Pandas
* Scikit-learn
* K-Means Clustering
* Joblib
* Streamlit
* Jupyter Notebook

## Project Structure

```text
customer-segmentation/
│
├── customer_segmentation_analysis.ipynb
├── app.py
├── kmeans_model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser where customer details can be entered to predict the customer segment.

