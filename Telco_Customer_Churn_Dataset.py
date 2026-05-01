# =============================================================================
# DATA CLEANING & PREPARATION ROADMAP
# Dataset: Telco Customer Churn Dataset
# Columns: customerID, gender, SeniorCitizen, Partner, Dependents, tenure, PhoneService, MultipleLines, InternetService, OnlineSecurity, OnlineBackup, DeviceProtection, TechSupport, StreamingTV, StreamingMovies, Contract, PaperlessBilling, PaymentMethod, MonthlyCharges, TotalCharges, Churn

# =============================================================================
import pandas as pd
import re
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# =============================================================================
# STEP 0: LOAD THE DATA
# =============================================================================

# Step 1 — Load the data
df = pd.read_csv('D:\INTERNSHIP (DATA ANALYSTIC)\Future Interns\TASK 2\Telco Customer Churn Dataset.csv', encoding="ISO-8859-1")

# Preview
# print("Shape:", df.shape)
# print("\nFirst 5 rows:")
# print(df.head())

# Step 2 — Remove duplicate rows
df= df.drop_duplicates()

df['TotalCharges']= df['TotalCharges'].astype(str).str.strip()
df['TotalCharges']= pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges']=df['TotalCharges'].fillna(0)

df['Churn_Flag'] = df['Churn'].map({'Yes':1,'No':0})

df['gender']=df['gender'].str.strip()
df['Partner']=df['Partner'].str.strip()
df['Dependents']=df['Dependents'].str.strip()
df['PhoneService']=df['PhoneService'].str.strip()
df['MultipleLines']=df['MultipleLines'].str.strip()
df['InternetService']=df['InternetService'].str.strip()
df['OnlineSecurity']=df['OnlineSecurity'].str.strip()
df['OnlineBackup']=df['OnlineBackup'].str.strip()
df['DeviceProtection']=df['DeviceProtection'].str.strip()
df['TechSupport']=df['TechSupport'].str.strip()
df['StreamingTV']=df['StreamingTV'].str.strip()
df['StreamingMovies']=df['StreamingMovies'].str.strip()
df['Contract']=df['Contract'].str.strip()
df['PaperlessBilling']=df['PaperlessBilling'].str.strip()
df['PaymentMethod']=df['PaymentMethod'].str.strip()
df['Churn']=df['Churn'].str.strip()

# df.to_csv('Telco_Cleaned.csv', index=False)


# Business questions
# Do month-to-month customers churn more?
Churn_by_Contract=df.groupby('Contract')['Churn_Flag'].mean()*100
print(Churn_by_Contract)
print('\n')
Churn_by_senior_citizens=df.groupby('SeniorCitizen')['Churn_Flag'].mean()*100
print(Churn_by_senior_citizens)
print('\n')
Churn_by_high_bill=pd.cut(df['MonthlyCharges'],bins=[0,30,60,90,120])
print(Churn_by_high_bill)
print('\n')
Churn_by_Tech_support=df.groupby('TechSupport')['Churn_Flag'].mean()*100
print(Churn_by_Tech_support)
print('\n')
Churn_by_InternetService=df.groupby('InternetService')['Churn_Flag'].mean()*100
print(Churn_by_InternetService)
print('\n')
Churn_by_New_customers=df.groupby('tenure')['Churn_Flag'].mean().rolling(3).mean()
print(Churn_by_New_customers)
print('\n')
monthly_revenue_lost=df[df['Churn_Flag']==1]['MonthlyCharges'].sum()
print(monthly_revenue_lost)
print('\n')
customer_spends=df[df['Churn_Flag']==1]['TotalCharges'].mean()
print(customer_spends)