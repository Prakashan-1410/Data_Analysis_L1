import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_rfm_analysis():
    print(" Starting Day 3: Customer Segmentation (RFM Analysis)...")
    
    # 1. Load Data
    try:
        df = pd.read_excel("Master_Insurance_Data.xlsx")
    except FileNotFoundError:
        print(" Error: 'Master_Insurance_Data.xlsx' not found.")
        return

    # Ensure Claim_Date is a datetime object
    df['Claim_Date'] = pd.to_datetime(df['Claim_Date'])
    
    # Define the "current date" as the most recent claim in the dataset to calculate Recency
    analysis_date = df['Claim_Date'].max()

    print(" Calculating Recency, Frequency, and Monetary Values...")
    
    # 2. Calculate RFM Metrics per Customer
    rfm = df.groupby('Customer_ID').agg({
        'Claim_Date': lambda x: (analysis_date - x.max()).days, # Recency: Days since last claim
        'Claim_ID': 'count',                                    # Frequency: Number of claims
        'Claim_Amount': 'sum'                                   # Monetary: Total Claim Amount
    }).reset_index()

    # Rename columns to standard RFM names
    rfm.columns = ['Customer_ID', 'Recency', 'Frequency', 'Monetary']

    print(" Scoring Customers into Segments...")
    
    # 3. Score the Metrics (1 to 3 scale, where 3 is High Risk/High Value)
    # For Recency: Lower days means more recent (higher risk of ongoing litigation)
    rfm['R_Score'] = pd.qcut(rfm['Recency'], q=3, labels=[3, 2, 1]) 
    
    # For Frequency: Most people only have 1 or 2 claims, so we use custom bins
    def score_frequency(f):
        if f == 1: return 1
        elif f == 2: return 2
        else: return 3
    rfm['F_Score'] = rfm['Frequency'].apply(score_frequency)
    
    # For Monetary: Higher claim amount = higher financial risk
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], q=3, labels=[1, 2, 3])

    # 4. Create the final RFM Segment
    # Combine scores into a single string like "313"
    rfm['RFM_Segment'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

    # Map scores to Business Risk Labels
    def assign_risk_label(row):
        if row['F_Score'] == 3 and row['M_Score'] == 3:
            return "High-Risk Repeat Claimant"
        elif row['M_Score'] == 3:
            return "High-Value Claimant"
        elif row['F_Score'] == 1 and row['M_Score'] == 1:
            return "Low-Risk Single Claimant"
        else:
            return "Standard Claimant"

    rfm['Risk_Category'] = rfm.apply(assign_risk_label, axis=1)

    # 5. Export RFM Data
    rfm.to_excel("Customer_RFM_Segments.xlsx", index=False)
    print(" Saved segmented customer profiles to 'Customer_RFM_Segments.xlsx'")

    # 6. Generate Visualization
    os.makedirs("EDA_Charts", exist_ok=True)
    plt.figure(figsize=(10, 6))
    
    # Count the number of customers in each risk category
    segment_counts = rfm['Risk_Category'].value_counts()
    
    sns.barplot(x=segment_counts.values, y=segment_counts.index, palette="viridis")
    plt.title('Customer Segmentation by Claim Risk (RFM)', fontsize=14)
    plt.xlabel('Number of Customers', fontsize=12)
    plt.ylabel('Risk Category', fontsize=12)
    plt.savefig("EDA_Charts/5_RFM_Risk_Segments.png", bbox_inches='tight')
    plt.close()
    
    print(" Saved segmentation chart to 'EDA_Charts/5_RFM_Risk_Segments.png'")
    print(" Day 3 RFM Analysis Complete!")

if __name__ == "__main__":
    run_rfm_analysis()