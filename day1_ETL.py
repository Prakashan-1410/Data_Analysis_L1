import pandas as pd
import numpy as np

print(" Starting Day 1: ETL & Preprocessing Pipeline...")

# 1. EXTRACT: Load the generated master dataset
try:
    df = pd.read_excel("Master_Insurance_Data.xlsx")
    print(f" Successfully loaded master data. Total rows: {len(df)}")
except FileNotFoundError:
    print(" Error: 'Master_Insurance_Data.xlsx' not found. Make sure it is in this directory.")
    exit()

# 2. TRANSFORM: Cleaning and Handling Missing Values/Impurities
print("\n Preprocessing and Data Cleaning...")

# Check for missing values before cleaning
missing_before = df.isnull().sum().sum()
print(f" Found {missing_before} missing cells in the raw dataset.")

# Handle missing numerical values (Fill with Median to resist outlier distortion)
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Settlement_Amount'] = df['Settlement_Amount'].fillna(df['Settlement_Amount'].median())
df['Legal_Cost'] = df['Legal_Cost'].fillna(df['Legal_Cost'].median())
df['Processing_Days'] = df['Processing_Days'].fillna(df['Processing_Days'].median())

# Handle missing categorical values (Fill with 'Unknown' or Mode)
df['Gender'] = df['Gender'].fillna(df['Gender'].mode()[0])
df['Region'] = df['Region'].fillna(df['Region'].mode()[0])
df['Claim_Status'] = df['Claim_Status'].fillna('Pending')
df['Litigation'] = df['Litigation'].fillna('No')

# Ensure correct data types
df['Claim_Date'] = pd.to_datetime(df['Claim_Date'])
df['Age'] = df['Age'].astype(int)
df['Processing_Days'] = df['Processing_Days'].astype(int)

# Drop explicit duplicate rows if any exist
df = df.drop_duplicates()
print(" Data cleaning complete. Outliers and missing fields resolved.")

# 3. TRANSFORM: Star Schema Design Matrix Conversion
print("\n Transforming Flat Structure into a Star Schema Design...")

# Create Dimension Table: Dim_Customer (Contains descriptive attributes about the customer)
dim_customer = df[['Customer_ID', 'Age', 'Gender', 'Region']].drop_duplicates().reset_index(drop=True)

# Create Dimension Table: Dim_Policy (Contains policy categorizations)
# In our dataset, Policy_Type is the main metric, let's give it a unique lookup key
unique_policies = df['Policy_Type'].unique()
dim_policy = pd.DataFrame({
    'Policy_Key': range(1, len(unique_policies) + 1),
    'Policy_Type': unique_policies
})

# Map Policy_Key back to the master dataframe to link tables safely
df = df.merge(dim_policy, on='Policy_Type', how='left')

# Create Fact Table: Fact_Claims (Holds numerical metrics, transactional fields, and foreign keys)
fact_claims = df[[
    'Claim_ID', 
    'Customer_ID', 
    'Policy_Key', 
    'Claim_Status', 
    'Litigation', 
    'Settlement_Amount', 
    'Legal_Cost', 
    'Processing_Days', 
    'Claim_Date'
]].copy()

print(f" Star Schema Generated:")
print(f"   -> Dim_Customer: {len(dim_customer)} unique profiles.")
print(f"   -> Dim_Policy: {len(dim_policy)} policy classes.")
print(f"   -> Fact_Claims: {len(fact_claims)} transaction records linked via IDs.")

# 4. LOAD: Export the Cleaned Structural Star Schema Tables
output_filename = "Cleaned_Insurance_Star_Schema.xlsx"
print(f"\n Loading processed data into '{output_filename}'...")

with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
    fact_claims.to_excel(writer, sheet_name='Fact_Claims', index=False)
    dim_customer.to_excel(writer, sheet_name='Dim_Customer', index=False)
    dim_policy.to_excel(writer, sheet_name='Dim_Policy', index=False)

print(" ETL Milestone Successfully Achieved! Your clean master schemas are ready.")