Fraud Detection in Financial Transactions

This repository contains an end-to-end Machine Learning project for detecting fraudulent financial transactions. The project covers data analysis, feature engineering, preprocessing, model building, and deployment using Streamlit.

Project Description

Fraud detection is a critical problem in financial systems due to high class imbalance and complex transaction patterns. In this project, a Machine Learning model is developed to classify transactions as fraudulent or non-fraudulent using structured transaction data.

The complete workflow—from raw data exploration to a deployed web application—has been implemented.

Workflow

Exploratory Data Analysis (EDA)

Data cleaning and preprocessing

Feature engineering

Machine learning pipeline creation

Model training and serialization

Deployment using Streamlit

Repository Contents

Untitled8.ipynb – Notebook containing EDA, preprocessing, feature engineering, and model training

app.py – Streamlit application for model inference

frauddetection.pkl – Trained machine learning model

logs.txt – Logs and notes from experiments

Model

A supervised machine learning model was trained on preprocessed transaction data using a pipeline to ensure consistent transformations during training and inference. The trained model is saved using pickle and loaded directly in the Streamlit application.

Deployment

The model is deployed using Streamlit, allowing users to input transaction details and receive real-time fraud predictions through a simple web interface.

How to Run
pip install streamlit scikit-learn pandas numpy
streamlit run app.py

Applications

Financial fraud detection systems

Transaction risk analysis

Machine learning deployment demonstration

Author

Anish Yadav
