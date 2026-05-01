# 📊 Telco Customer Churn Analysis

## 📌 Project Overview
This project analyzes customer churn behavior using the Telco Customer Churn dataset.  
The main goal is to find patterns and factors that cause customers to leave the service.

---

## 📁 Dataset Details
- Dataset: Telco Customer Churn Dataset  
- Includes:
  - Customer details (gender, senior citizen, partner, etc.)
  - Services used (internet, phone, streaming)
  - Account info (tenure, contract type, payment method)
  - Charges (monthly & total)
  - Target: Churn (Yes/No)

---

## ⚙️ Data Cleaning & Preparation
Steps performed:
- Removed duplicate rows  
- Converted `TotalCharges` to numeric  
- Handled missing values  
- Removed extra spaces from columns  
- Created `Churn_Flag` column (Yes=1, No=0)

---

## 📊 Business Questions
- Do month-to-month customers churn more?  
- Do senior citizens churn more?  
- Does high monthly charge increase churn?  
- Does tech support reduce churn?  
- Which internet service has higher churn?  
- Do new customers churn more?  
- How much revenue is lost due to churn?  

---

## 📈 Analysis Performed
- GroupBy analysis  
- Churn percentage calculation  
- Customer segmentation  
- Rolling average on tenure  
- Revenue loss calculation  

---

## 🛠️ Technologies Used
- Python  
- Pandas  
- NumPy  
- Matplotlib  
- Seaborn  

---

## 📂 Project Structure
```
Telco Customer Churn Dataset.csv
Telco_Cleaned.csv
Telco_Customer_Churn_Dataset.py
Dashboard task 2.pbix
README.md
```

---

## 📌 Key Insights
- Month-to-month customers have higher churn  
- Customers without tech support churn more  
- High monthly charges increase churn  
- New customers are more likely to churn  

---

## 🚀 How to Run

### 1. Install libraries
```
pip install pandas numpy matplotlib seaborn
```

### 2. Run script
```
python Telco_Customer_Churn_Dataset.py
```

---

## 📊 Dashboard
Power BI dashboard (.pbix file) is included to visualize churn trends and insights.

---

## 👨‍💻 Author
Pankaj Yadav

---

## ⭐ Conclusion
This project helps understand customer behavior and supports better decision-making to reduce churn and increase revenue.