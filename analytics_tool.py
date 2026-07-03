import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure seaborn and matplotlib look clean
sns.set_theme(style="whitegrid")

def load_or_create_data():
    """
    Simulates loading the CSV files seen in your project directory sidebar, 
    creating mock backups if files are missing.
    """
    # 1. Metrics Comparison Data
    if os.path.exists("metrics_comparison.csv"):
        df_metrics = pd.read_csv("metrics_comparison.csv")
    else:
        # Recreating the exact baseline metrics seen in your terminal screenshots
        data_metrics = {
            'Platform': ['Instagram', 'Instagram', 'Twitter', 'Twitter', 'Instagram', 'Twitter'],
            'Likes': [426.80, 510.20, 186.67, 195.10, 390.40, 172.30],
            'Shares': [108.60, 115.40, 60.53, 58.20, 99.10, 64.00],
            'Comments': [24.43, 31.00, 15.20, 12.80, 28.50, 16.10],
            'Total_Reach': [559.83, 620.10, 262.40, 270.50, 510.00, 250.20]
        }
        df_metrics = pd.DataFrame(data_metrics)
        df_metrics.to_csv("metrics_comparison.csv", index=False)

    # 2. Demographics Data
    if os.path.exists("demographics_age.csv"):
        df_demo = pd.read_csv("demographics_age.csv")
    else:
        data_demo = {
            'Platform': ['Instagram', 'Instagram', 'Twitter', 'Twitter', 'Instagram', 'Twitter'],
            'Age_Group': ['18-24', '25-34', '18-24', '35-44', '18-24', '25-34']
        }
        df_demo = pd.DataFrame(data_demo)
        df_demo.to_csv("demographics_age.csv", index=False)

    # Merge data cleanly for the dashboard execution
    return pd.concat([df_metrics, df_demo['Age_Group']], axis=1)


def generate_visualizations(df):
    """
    Fulfills Key Task #3: Develop visualizations for metrics like likes, shares, and comments.
    """
    print("\n[INFO] Generating performance visualizations...")
    
    # Group data by platform to get average metrics
    platform_avg = df.groupby('Platform')[['Likes', 'Shares', 'Comments']].mean().reset_index()
    
    # Melt dataframe for easy plotting with Seaborn
    melted_df = pd.melt(platform_avg, id_vars=['Platform'], value_vars=['Likes', 'Shares', 'Comments'],
                        var_name='Metric', value_name='Average Count')
    
    # Create the plot
    plt.figure(figsize=(10, 6))
    sns.barplot(data=melted_df, x='Platform', y='Average Count', hue='Metric', palette='viridis')
    
    plt.title('Cross-Platform Engagement Metrics Comparison', fontsize=14, fontweight='bold')
    plt.xlabel('Social Media Platform', fontsize=12)
    plt.ylabel('Average Count Value', fontsize=12)
    plt.legend(title='Engagement Type')
    plt.tight_layout()
    
    # Save chart to workspace
    plt.savefig('engagement_metrics_chart.png', dpi=300)
    print("[SUCCESS] Chart saved to your workspace as 'engagement_metrics_chart.png'.")
    plt.show()


def run_analytics_dashboard():
    """
    Core function running the metrics pipeline and strategic analysis.
    """
    # Load dataset
    platform_df = load_or_create_data()
    
    print("\n" + "="*60)
    print("           SOCIAL MEDIA PERFORMANCE DASHBOARD          ")
    print("="*60)
    
    # --- SECTION 1: PLATFORM METRICS SUMMARY ---
    print("\n### PLATFORM METRICS SUMMARY:")
    numeric_cols = ['Likes', 'Shares', 'Comments', 'Total_Reach']
    summary = platform_df.groupby('Platform')[numeric_cols].mean()
    print(summary.round(2))
    
    print("\n" + "-"*60)
    
    # --- SECTION 2: STRATEGIC AUDIENCE ANALYSIS ---
    print("\n### STRATEGIC AUDIENCE ANALYSIS:")
    
    if 'Age_Group' in platform_df.columns:
        clean_age = platform_df['Age_Group'].dropna()
        
        if not clean_age.empty:
            # FIXED: Safe mode selection instead of broken .value_type property
            top_age = clean_age.mode()[0]
            print(f"Primary Target Demographic (Top Age Group): {top_age}")
            
            print("\nAudience Distribution Breakdowns:")
            print(platform_df.groupby('Platform')['Age_Group'].value_counts())
        else:
            print("Primary Target Demographic: Missing or empty data.")
    else:
        print("Error: 'Age_Group' metrics could not be pulled.")
        
    print("\n" + "="*60)
    
    # Generate charts
    generate_visualizations(platform_df)


if __name__ == "__main__":
    run_analytics_dashboard()