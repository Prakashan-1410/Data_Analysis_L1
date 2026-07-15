import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def generate_eda_charts():
    print(" Starting Day 2 Exploratory Data Analysis (Visualizations)...")
    
    # 1. Load the Master Dataset
    try:
        df = pd.read_excel("Master_Insurance_Data.xlsx")
        print(f" Loaded master data with {len(df)} records.")
    except FileNotFoundError:
        print(" Error: 'Master_Insurance_Data.xlsx' not found.")
        return

    # Create a directory to save the output charts
    output_dir = "EDA_Charts"
    os.makedirs(output_dir, exist_ok=True)
    
    # Set the visual style for professional charts
    sns.set_theme(style="whitegrid")

    print(" Generating Chart 1: Distribution of Legal Costs...")
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Legal_Cost'].dropna(), bins=40, kde=True, color='crimson')
    plt.title('Distribution of Legal Costs Across All Claims', fontsize=14)
    plt.xlabel('Legal Cost ($)', fontsize=12)
    plt.ylabel('Frequency', fontsize=12)
    plt.savefig(f"{output_dir}/1_Legal_Cost_Distribution.png", bbox_inches='tight')
    plt.close()

    print(" Generating Chart 2: Legal Costs vs. Litigation Status (Outlier Detection)...")
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=df, x='Litigation', y='Legal_Cost', palette='Set2')
    plt.title('Legal Costs Comparison: Litigated vs Non-Litigated Cases', fontsize=14)
    plt.xlabel('Litigation Status', fontsize=12)
    plt.ylabel('Legal Cost ($)', fontsize=12)
    plt.savefig(f"{output_dir}/2_Litigation_Boxplot.png", bbox_inches='tight')
    plt.close()

    print(" Generating Chart 3: Claim Status Breakdown...")
    plt.figure(figsize=(8, 6))
    status_counts = df['Claim_Status'].value_counts()
    plt.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Proportion of Claims by Status', fontsize=14)
    plt.savefig(f"{output_dir}/3_Claim_Status_Pie.png", bbox_inches='tight')
    plt.close()

    print(" Generating Chart 4: Correlation Heatmap of Financial Metrics...")
    plt.figure(figsize=(10, 8))
    # Select only numeric financial columns for correlation
    numeric_cols = ['Age', 'Premium_Amount', 'Claim_Amount', 'Settlement_Amount', 'Legal_Cost', 'Processing_Days']
    corr_matrix = df[numeric_cols].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
    plt.title('Correlation Heatmap of Numerical Features', fontsize=14)
    plt.savefig(f"{output_dir}/4_Correlation_Heatmap.png", bbox_inches='tight')
    plt.close()

    print(f" Success! All 4 EDA charts have been saved in the '{output_dir}' folder.")

if __name__ == "__main__":
    generate_eda_charts()