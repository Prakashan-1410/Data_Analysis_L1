import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker()

np.random.seed(42)
random.seed(42)

records = 15000

regions = ["North", "South", "East", "West"]
policy_types = ["Health", "Motor", "Property", "Life"]
accident_types = [
    "Minor Accident",
    "Major Accident",
    "Fire",
    "Flood",
    "Theft",
    "Medical"
]
claim_status = ["Approved", "Rejected", "Pending"]

data = []

for i in range(records):
    age = np.random.randint(18, 75)
    gender = random.choice(["Male", "Female"])
    region = random.choice(regions)
    policy = random.choice(policy_types)
    premium = np.random.randint(5000, 50000)
    claim_amount = np.random.randint(5000, 1000000)
    accident = random.choice(accident_types)
    severity = random.choice(["Low", "Medium", "High"])
    
    fraud = np.random.choice(
        ["Yes", "No"],
        p=[0.08, 0.92]
    )

    lawyer = np.random.choice(
        ["Yes", "No"],
        p=[0.25, 0.75]
    )

    negotiation = np.random.randint(0, 6)
    status = random.choice(claim_status)

    # Litigation Logic
    if (
        claim_amount > 500000 or
        fraud == "Yes" or
        lawyer == "Yes"
    ):
        litigation = np.random.choice(
            ["Yes", "No"],
            p=[0.75, 0.25]
        )
    else:
        litigation = np.random.choice(
            ["Yes", "No"],
            p=[0.10, 0.90]
        )

    if status == "Approved":
        settlement = int(claim_amount * np.random.uniform(0.6, 1.0))
    else:
        settlement = 0

    if litigation == "Yes":
        legal_cost = np.random.randint(20000, 150000)
    else:
        legal_cost = np.random.randint(1000, 20000)

    processing_days = np.random.randint(2, 180)

    claim_date = fake.date_between(
        start_date='-3y',
        end_date='today'
    )

    data.append([
        f"CLM{i+1:06}",
        f"CUST{np.random.randint(1000,9999)}",
        age,
        gender,
        region,
        policy,
        premium,
        claim_amount,
        accident,
        severity,
        fraud,
        lawyer,
        negotiation,
        status,
        litigation,
        settlement,
        legal_cost,
        processing_days,
        claim_date
    ])

columns = [
    "Claim_ID",
    "Customer_ID",
    "Age",
    "Gender",
    "Region",
    "Policy_Type",
    "Premium_Amount",
    "Claim_Amount",
    "Accident_Type",
    "Claim_Severity",
    "Fraud_Flag",
    "Lawyer_Involved",
    "Negotiation_Attempts",
    "Claim_Status",
    "Litigation",
    "Settlement_Amount",
    "Legal_Cost",
    "Processing_Days",
    "Claim_Date"
]

df = pd.DataFrame(data, columns=columns)

# Introduce some missing values
for col in ["Age", "Premium_Amount", "Claim_Amount"]:
    df.loc[df.sample(frac=0.02).index, col] = np.nan

# Add duplicate rows
duplicates = df.sample(200)
df = pd.concat([df, duplicates], ignore_index=True)

# Save to Excel (requires openpyxl installed in Step 1)
df.to_excel(
    "Master_Insurance_Data.xlsx",
    index=False
)

print("✅ Dataset Created Successfully!")
print("\n--- First 5 Rows ---")
print(df.head())
print(f"\nTotal Rows generated (including duplicates): {len(df)}")