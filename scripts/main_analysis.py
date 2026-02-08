"""
Main Analysis Script - Customer Churn and Revenue Analysis
Technical Test for Iliad Group - Data Science Position

This script answers the initial analysis questions:
1. Cohort Analysis - Number of users per cohort
2. Churn Analysis - Retention curves and monthly churn rates
3. Bills Analysis - Revenue metrics by group and tenure
"""

import os
import yaml
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

# ============================================================================
# SETUP
# ============================================================================

# Configure paths
project_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(project_dir, 'data', 'fake_liste_users_revo_130122.yaml')
output_dir = os.path.join(project_dir, 'output')
os.makedirs(output_dir, exist_ok=True)

# Configure plotting
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# ============================================================================
# DATA LOADING AND PREPARATION
# ============================================================================

def load_and_prepare_data(data_path):
    """Load YAML data and prepare for analysis."""
    print("Loading data...")
    with open(data_path, 'r') as file:
        users_list = yaml.load(file, Loader=yaml.FullLoader)
    
    df = pd.DataFrame(users_list)
    
    # Convert dates
    df['recruit_year_month'] = pd.to_datetime(df['recruit_year_month'])
    df['cancel_year_month'] = df['cancel_year_month'].apply(
        lambda x: pd.to_datetime(x) if x != 'N/A' else pd.NaT
    )
    df['duration_month'] = pd.to_numeric(df['duration_month'], errors='coerce')
    
    # Create target variable and tenure
    df['churned'] = (~df['cancel_year_month'].isna()).astype(int)
    
    reference_date = pd.to_datetime('2022-01-13')
    df['tenure_months'] = ((reference_date - df['recruit_year_month']) / pd.Timedelta(days=30.44)).round(0).astype(int)
    df.loc[df['churned'] == 1, 'tenure_months'] = df.loc[df['churned'] == 1, 'duration_month'].astype(int)
    
    # Create cohort variables
    df['recruit_cohort'] = df['recruit_year_month'].dt.to_period('M')
    df['cancel_cohort'] = df['cancel_year_month'].dt.to_period('M')
    
    return df

df = load_and_prepare_data(data_path)
print(f"Data loaded: {len(df):,} users | Churn rate: {df['churned'].mean():.1%}")



# ============================================================================
# 2. CHURN ANALYSIS - INITIAL QUESTIONS
# ============================================================================

print("\n" + "="*80)
print("CHURN ANALYSIS")
print("="*80)

# Q1: Cohort sizes
print("\nQ1: Users per recruitment cohort:")
cohort_sizes = df.groupby('recruit_cohort').size().reset_index(name='initial_users')
print(cohort_sizes.to_string(index=False))
# ============================================================================
# CHURN ANALYSIS
# ============================================================================

print("\n" + "="*80)
print("CHURN ANALYSIS")
print("="*80)

# Cohort sizes
print("\nCohort Analysis:")
cohort_sizes = df.groupby('recruit_cohort').size()
print(f"  • {cohort_sizes.iloc[0]:,} users (Cohort 1: {cohort_sizes.index[0]})")
print(f"  • {cohort_sizes.iloc[1]:,} users (Cohort 2: {cohort_sizes.index[1]})")

# Retention analysis
print("\nRetention Summary:")
cohort_retention = df.groupby('recruit_cohort').agg({
    'churned': ['count', 'sum', 'mean']
}).round(3)
cohort_retention.columns = ['Total Users', 'Churned', 'Churn Rate']
cohort_retention['Retention Rate'] = 1 - cohort_retention['Churn Rate']
cohort_retention['Remaining Users'] = cohort_retention['Total Users'] - cohort_retention['Churned']
print(cohort_retention[['Total Users', 'Remaining Users', 'Churned', 'Retention Rate']])

# Monthly churn calculation
def calculate_monthly_churn(df):
    """Calculate monthly churn rate by tenure."""
    monthly_churn = []
    
    for cohort in sorted(df['recruit_cohort'].unique()):
        cohort_data = df[df['recruit_cohort'] == cohort].copy()
        min_month = cohort
        max_month = pd.Period('2022-01', freq='M')
        
        for month in pd.period_range(start=min_month, end=max_month, freq='M'):
            months_since_recruitment = (month - min_month).n
            eligible = (cohort_data['tenure_months'] >= months_since_recruitment).sum()
            churned = ((cohort_data['cancel_cohort'] == month) & (cohort_data['churned'] == 1)).sum()
            
            if eligible > 0:
                churn_rate = churned / eligible
                if churned > 0 or months_since_recruitment < 12:
                    monthly_churn.append({
                        'months_since_recruitment': months_since_recruitment,
                        'eligible_users': eligible,
                        'churned_this_month': churned,
                        'monthly_churn_rate': churn_rate
                    })
    
    return pd.DataFrame(monthly_churn)

monthly_churn = calculate_monthly_churn(df)
agg_monthly = monthly_churn.groupby('months_since_recruitment').agg({
    'eligible_users': 'sum',
    'churned_this_month': 'sum'
}).reset_index()
agg_monthly['monthly_churn_rate'] = agg_monthly['churned_this_month'] / agg_monthly['eligible_users']
agg_monthly = agg_monthly[agg_monthly['months_since_recruitment'] <= 60]

print("\nMonthly Churn Rate by Tenure (first 5 years):")
print(agg_monthly.head(12).to_string(index=False))


# ============================================================================
# BILLS ANALYSIS
# ============================================================================

print("\n" + "="*80)
print("BILLS ANALYSIS")
print("="*80)

print(f"\nOverall Statistics:")
print(f"  • Average bill: ${df['total_bill'].mean():.2f}")
print(f"  • Median bill: ${df['total_bill'].median():.2f}")
print(f"  • Std deviation: ${df['total_bill'].std():.2f}")

print(f"\nBy Cohort:")
print(df.groupby('recruit_cohort')['total_bill'].agg(['mean', 'median']).round(2))

print(f"\nBy Churn Status:")
print(df.groupby('churned')['total_bill'].agg(['mean', 'median', 'count']).round(2))

print(f"\nBy Connection Type:")
print(df.groupby('fiber_or_adsl')['total_bill'].agg(['mean', 'median', 'count']).round(2))

print(f"\nBy Retention Offer:")
print(df.groupby('has_retention')['total_bill'].agg(['mean', 'median', 'count']).round(2))

# Tenure buckets
df['tenure_bucket'] = pd.cut(df['tenure_months'], 
                              bins=[0, 6, 12, 18, 24, 30, 36, 42, 48, 60, 100],
                              labels=['0-6', '6-12', '12-18', '18-24', '24-30', '30-36', '36-42', '42-48', '48-60', '60+'])

print(f"\nBy Tenure:")
print(df.groupby('tenure_bucket', observed=True)['total_bill'].agg(['mean', 'median']).round(2))


# ============================================================================
# VISUALIZATIONS
# ============================================================================

print("\n" + "="*80)
print("GENERATING VISUALIZATIONS...")
print("="*80)

# Chart 1: Retention curves
fig, ax = plt.subplots(figsize=(12, 7))
for cohort in sorted(df['recruit_cohort'].unique()):
    cohort_data = df[df['recruit_cohort'] == cohort].copy()
    tenure_points = range(0, int(cohort_data['tenure_months'].max()) + 12, 6)
    retention_pcts = []
    
    for tenure in tenure_points:
        users_at_tenure = (cohort_data['tenure_months'] >= tenure).sum()
        if users_at_tenure > 0:
            active = ((cohort_data['tenure_months'] >= tenure) & (cohort_data['churned'] == 0)).sum()
            retention_pcts.append(active / users_at_tenure * 100)
        else:
            retention_pcts.append(0)
    
    ax.plot(tenure_points[:len(retention_pcts)], retention_pcts, marker='o', label=str(cohort), linewidth=2)

ax.set_xlabel('Tenure (months)', fontsize=12, fontweight='bold')
ax.set_ylabel('Retention Rate (%)', fontsize=12, fontweight='bold')
ax.set_title('User Retention Curves by Recruitment Cohort', fontsize=14, fontweight='bold')
ax.legend(title='Cohort', bbox_to_anchor=(1.05, 1), loc='upper left')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '01_retention_curves.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 01_retention_curves.png")
plt.close()

# Chart 2: Monthly churn rate
fig, ax = plt.subplots(figsize=(12, 7))
ax.bar(agg_monthly['months_since_recruitment'], agg_monthly['monthly_churn_rate'] * 100, 
       color='coral', alpha=0.7, width=0.8)
ax.set_xlabel('Months Since Recruitment', fontsize=12, fontweight='bold')
ax.set_ylabel('Monthly Churn Rate (%)', fontsize=12, fontweight='bold')
ax.set_title('Monthly Churn Rate by Tenure', fontsize=14, fontweight='bold')
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '02_monthly_churn_rate.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 02_monthly_churn_rate.png")
plt.close()

# Chart 3: Average bill by tenure
fig, ax = plt.subplots(figsize=(12, 7))
bill_tenure = df.groupby('tenure_bucket', observed=True)['total_bill'].mean()
bill_tenure.plot(kind='bar', ax=ax, color='steelblue', alpha=0.7)
ax.set_xlabel('Tenure (months)', fontsize=12, fontweight='bold')
ax.set_ylabel('Average Total Bill ($)', fontsize=12, fontweight='bold')
ax.set_title('Average Total Bill by Customer Tenure', fontsize=14, fontweight='bold')
ax.tick_params(axis='x', rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '03_bill_by_tenure.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 03_bill_by_tenure.png")
plt.close()

# Chart 4: Bill comparison (active vs churned)
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

active_bills = df[df['churned'] == 0]['total_bill']
churned_bills = df[df['churned'] == 1]['total_bill']

axes[0].hist([active_bills, churned_bills], label=['Active', 'Churned'], bins=30, alpha=0.7)
axes[0].set_xlabel('Total Bill ($)', fontsize=12, fontweight='bold')
axes[0].set_ylabel('Count', fontsize=12, fontweight='bold')
axes[0].set_title('Distribution of Total Bills', fontsize=12, fontweight='bold')
axes[0].legend()
axes[0].grid(True, alpha=0.3, axis='y')

axes[1].boxplot([active_bills, churned_bills], labels=['Active', 'Churned'], patch_artist=True)
axes[1].set_ylabel('Total Bill ($)', fontsize=12, fontweight='bold')
axes[1].set_title('Bill Distribution Comparison', fontsize=12, fontweight='bold')
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '04_bill_comparison.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 04_bill_comparison.png")
plt.close()

# Chart 5: Bill by connection type
fig, ax = plt.subplots(figsize=(12, 7))
connection_churn = df.groupby(['fiber_or_adsl', 'churned'])['total_bill'].mean().unstack()
connection_churn.index = ['ADSL', 'Fiber']
connection_churn.columns = ['Active', 'Churned']
connection_churn.plot(kind='bar', ax=ax, color=['green', 'red'], alpha=0.7, width=0.6)
ax.set_xlabel('Connection Type', fontsize=12, fontweight='bold')
ax.set_ylabel('Average Total Bill ($)', fontsize=12, fontweight='bold')
ax.set_title('Average Bill by Connection Type and Customer Status', fontsize=14, fontweight='bold')
ax.tick_params(axis='x', rotation=0)
ax.legend(title='Status')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '05_bill_by_connection.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 05_bill_by_connection.png")
plt.close()

print("\n" + "="*80)
print("MAIN ANALYSIS COMPLETE!")
print("="*80)
print(f"\nSummary:")
print(f"  • Total users: {len(df):,}")
print(f"  • Active: {(df['churned'] == 0).sum():,} | Churned: {(df['churned'] == 1).sum():,}")
print(f"  • Overall churn rate: {df['churned'].mean():.1%}")
print(f"  • Average customer bill: ${df['total_bill'].mean():.2f}")
print(f"  • Average tenure: {df['tenure_months'].mean():.1f} months")
print(f"\nOutputs saved to: {output_dir}")

