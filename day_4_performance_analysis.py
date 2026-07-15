import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_performance_analysis():
    print("🚀 Starting Day 4: Performance Metrics & Portfolio Health Analysis...")
    
    # 1. Load Data
    try:
        df = pd.read_excel("Master_Insurance_Data.xlsx")
        print(f"✅ Loaded dataset with {len(df)} records.")
    except FileNotFoundError:
        print("❌ Error: 'Master_Insurance_Data.xlsx' not found. Please ensure it is in the directory.")
        return

    # Create a directory to save the output charts
    output_dir = "Performance_Charts"
    os.makedirs(output_dir, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 2. Global KPI Calculation
    total_revenue = df['Premium_Amount'].sum()
    total_settlements = df['Settlement_Amount'].sum()
    global_loss_ratio = (total_settlements / total_revenue) * 100

    print("\n================ GLOBAL KPIs ================")
    print(f"💰 Total Premium Revenue: ${total_revenue:,.2f}")
    print(f"📉 Total Settlement Payouts: ${total_settlements:,.2f}")
    print(f"📊 Global Loss Ratio: {global_loss_ratio:.2f}%")
    print("=============================================\n")

    # 3. Performance by Region
    print("🧮 Calculating Regional Performance Metrics...")
    regional_perf = df.groupby('Region').agg(
        Total_Revenue=('Premium_Amount', 'sum'),
        Total_Losses=('Settlement_Amount', 'sum')
    ).reset_index()
    
    regional_perf['Loss_Ratio_%'] = (regional_perf['Total_Losses'] / regional_perf['Total_Revenue']) * 100

    # 4. Visualization 1: Revenue vs Losses by Region
    plt.figure(figsize=(10, 6))
    
    # Melting the dataframe to plot Revenue and Losses side-by-side easily
    melted_region = pd.melt(regional_perf, id_vars="Region", value_vars=["Total_Revenue", "Total_Losses"], 
                            var_name="Metric", value_name="Amount")
    
    sns.barplot(data=melted_region, x="Region", y="Amount", hue="Metric", palette=["#2ecc71", "#e74c3c"])
    plt.title("Regional Performance: Premium Revenue vs Settlement Losses", fontsize=14)
    plt.ylabel("Amount ($)", fontsize=12)
    plt.xlabel("Region", fontsize=12)
    
    # Format y-axis as currency (Millions)
    ylabels = ['${:,.0f}M'.format(y/1000000) for y in plt.gca().get_yticks()]
    plt.gca().set_yticklabels(ylabels)
    
    plt.savefig(f"{output_dir}/1_Regional_Performance.png", bbox_inches='tight')
    plt.close()

    # 5. Performance by Policy Type
    print("🧮 Calculating Product (Policy) Profitability...")
    policy_perf = df.groupby('Policy_Type').agg(
        Total_Revenue=('Premium_Amount', 'sum'),
        Total_Losses=('Settlement_Amount', 'sum'),
        Total_Claims=('Claim_ID', 'count')
    ).reset_index()
    
    policy_perf['Loss_Ratio_%'] = (policy_perf['Total_Losses'] / policy_perf['Total_Revenue']) * 100
    
    # Sort by highest loss ratio to identify the riskiest policies
    policy_perf = policy_perf.sort_values(by='Loss_Ratio_%', ascending=False)

    # 6. Visualization 2: Loss Ratio by Policy Type
    plt.figure(figsize=(10, 6))
    sns.barplot(data=policy_perf, x="Loss_Ratio_%", y="Policy_Type", palette="rocket")
    
    # Add a vertical line for the global average loss ratio
    plt.axvline(global_loss_ratio, color='black', linestyle='--', label=f'Global Avg ({global_loss_ratio:.1f}%)')
    
    plt.title("Portfolio Health: Loss Ratio by Policy Type", fontsize=14)
    plt.xlabel("Loss Ratio (%) - Higher is Worse", fontsize=12)
    plt.ylabel("Policy Type", fontsize=12)
    plt.legend()
    plt.savefig(f"{output_dir}/2_Policy_Loss_Ratio.png", bbox_inches='tight')
    plt.close()

    # 7. Export the metrics to CSV for the final Command Center (Day 6)
    regional_perf.to_csv(f"{output_dir}/Regional_Metrics.csv", index=False)
    policy_perf.to_csv(f"{output_dir}/Policy_Metrics.csv", index=False)

    print(f"🎉 Success! Day 4 metrics exported and charts saved to '{output_dir}'.")

if __name__ == "__main__":
    run_performance_analysis()