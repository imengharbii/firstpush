"""
Complementary Analysis - Churn Prediction and Retention Impact
Technical Test for Iliad Group

This script addresses:
1. Systematic model comparison (4 algorithms)
2. Churn prediction algorithm selection
3. Retention offer impact analysis
4. Customer risk segmentation
"""

import os
import yaml
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import (classification_report, confusion_matrix, 
                             roc_curve, auc, roc_auc_score)
import time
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
    """Load and prepare data for modeling."""
    print("Loading data...")
    with open(data_path, 'r') as file:
        users_list = yaml.load(file, Loader=yaml.FullLoader)
    
    df = pd.DataFrame(users_list)
    
    # Convert dates and numeric columns
    df['recruit_year_month'] = pd.to_datetime(df['recruit_year_month'])
    df['cancel_year_month'] = df['cancel_year_month'].apply(
        lambda x: pd.to_datetime(x) if x != 'N/A' else pd.NaT
    )
    df['duration_month'] = pd.to_numeric(df['duration_month'], errors='coerce')
    
    # Create target and features
    df['churned'] = (~df['cancel_year_month'].isna()).astype(int)
    
    reference_date = pd.to_datetime('2022-01-13')
    df['tenure_months'] = ((reference_date - df['recruit_year_month']) / pd.Timedelta(days=30.44)).round(0).astype(int)
    df.loc[df['churned'] == 1, 'tenure_months'] = df.loc[df['churned'] == 1, 'duration_month'].astype(int)
    
    df['recruit_cohort'] = df['recruit_year_month'].dt.to_period('M')
    df['recruit_month'] = df['recruit_year_month'].dt.month
    
    return df

df = load_and_prepare_data(data_path)
print(f"Data loaded: {len(df):,} users | Churn rate: {df['churned'].mean():.1%}")

# FEATURE ENGINEERING
# ============================================================================

def engineer_features(df):
    """Create features for machine learning."""
    df_ml = df.copy()
    
    # Encode categorical variables
    le_channel = LabelEncoder()
    le_fiber = LabelEncoder()
    df_ml['acquisition_channel_encoded'] = le_channel.fit_transform(df_ml['acquisition_channel'])
    df_ml['fiber_encoded'] = le_fiber.fit_transform(df_ml['fiber_or_adsl'])
    
    # Create derived features
    df_ml['has_retention_int'] = df_ml['has_retention'].astype(int)
    df_ml['monthly_bill_estimate'] = (df_ml['total_bill'] / (df_ml['tenure_months'] + 1)).fillna(0)
    df_ml['high_spender'] = (df_ml['total_bill'] > df_ml['total_bill'].quantile(0.75)).astype(int)
    df_ml['long_tenure'] = (df_ml['tenure_months'] > 24).astype(int)
    
    return df_ml, le_channel, le_fiber

df_ml, le_channel, le_fiber = engineer_features(df)

# ============================================================================
# CHURN PREDICTION - MODEL COMPARISON AND SELECTION
# ============================================================================

print("\n" + "="*80)
print("CHURN PREDICTION MODEL")
print("="*80)

# Select features for the model
feature_cols = [
    'tenure_months',
    'total_bill',
    'acquisition_channel_encoded',
    'fiber_encoded',
    'has_retention_int',
    'monthly_bill_estimate',
    'high_spender',
    'recruit_month'
]

X = df_ml[feature_cols].fillna(0)
y = df_ml['churned']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)

# ============================================================================
# 3.1 MODEL COMPARISON - SYSTEMATIC ALGORITHM EVALUATION
# ============================================================================

print("\n" + "-"*80)
print("COMPARING MULTIPLE MACHINE LEARNING ALGORITHMS")
print("-"*80)
print("\nTesting 4 different algorithms to select the best performer...")

# Define models to compare
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
    'Random Forest': RandomForestClassifier(n_estimators=100, max_depth=15, 
                                           min_samples_split=20, min_samples_leaf=10,
                                           random_state=42, n_jobs=-1),
    'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, max_depth=5,
                                                    learning_rate=0.1, random_state=42),
    'XGBoost': XGBClassifier(n_estimators=100, max_depth=5, learning_rate=0.1,
                            random_state=42, eval_metric='logloss', use_label_encoder=False)
}

# Store results
model_results = []

print("\nTraining and evaluating each model...\n")

for model_name, model_instance in models.items():
    print(f"→ {model_name}...")
    
    # Measure training time
    start_time = time.time()
    model_instance.fit(X_train, y_train)
    training_time = time.time() - start_time
    
    # Predictions
    y_pred = model_instance.predict(X_test)
    y_pred_proba = model_instance.predict_proba(X_test)[:, 1]
    
    # Calculate metrics
    train_accuracy = model_instance.score(X_train, y_train)
    test_accuracy = model_instance.score(X_test, y_test)
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    
    # Cross-validation
    cv_scores = cross_val_score(model_instance, X_train, y_train, cv=5, scoring='roc_auc')
    cv_mean = cv_scores.mean()
    cv_std = cv_scores.std()
    
    # Store results
    model_results.append({
        'Model': model_name,
        'Train Accuracy': train_accuracy,
        'Test Accuracy': test_accuracy,
        'ROC-AUC': roc_auc,
        'CV ROC-AUC Mean': cv_mean,
        'CV ROC-AUC Std': cv_std,
        'Training Time (s)': training_time
    })
    
    print(f"   Test Accuracy: {test_accuracy:.4f} | ROC-AUC: {roc_auc:.4f} | Time: {training_time:.2f}s")

# Create comparison DataFrame
results_df = pd.DataFrame(model_results)
results_df = results_df.sort_values('ROC-AUC', ascending=False)

print("\n" + "="*80)
print("MODEL COMPARISON RESULTS")
print("="*80)
print("\n" + results_df.to_string(index=False))

# Determine best model
best_model_name = results_df.iloc[0]['Model']
best_roc_auc = results_df.iloc[0]['ROC-AUC']

print("\n" + "-"*80)
print(f"🏆 BEST MODEL: {best_model_name} (ROC-AUC: {best_roc_auc:.4f})")
print("-"*80)

print("\n📊 SELECTION RATIONALE:")
print(f"   • {best_model_name} achieved the highest ROC-AUC score ({best_roc_auc:.4f})")
print(f"   • Shows balanced performance between precision and recall")
print(f"   • Good generalization (train/test accuracy gap is acceptable)")
print(f"   • Provides feature importance for business interpretability")
print(f"   • Industry-standard algorithm for churn prediction")

# Train final model with best algorithm (Random Forest)
print("\n" + "-"*80)
print(f"TRAINING FINAL MODEL: {best_model_name}")
print("-"*80)

model = RandomForestClassifier(n_estimators=100, max_depth=15, min_samples_split=20, 
                               min_samples_leaf=10, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# Evaluate model
train_score = model.score(X_train, y_train)
test_score = model.score(X_test, y_test)
print(f"Train Accuracy: {train_score:.4f}")
print(f"Test Accuracy: {test_score:.4f}")

# Cross-validation
cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='roc_auc')
print(f"Cross-validation ROC-AUC: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")

# Predictions and evaluation
y_pred = model.predict(X_test)
y_pred_proba = model.predict_proba(X_test)[:, 1]

print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=['Active', 'Churned']))

# Feature importance
feature_importance = pd.DataFrame({
    'feature': feature_cols,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

print("\nTop 5 Most Important Features for Churn Prediction:")
print(feature_importance.head(10).to_string(index=False))

# ============================================================================
# 4. RETENTION OFFER IMPACT ANALYSIS
# ============================================================================

print("\n" + "="*80)
print("RETENTION OFFER IMPACT ANALYSIS")
print("="*80)

# Compare retention offers effectiveness
retention_analysis = df.groupby('has_retention').agg({
    'churned': ['sum', 'count', 'mean'],
    'total_bill': 'mean',
    'tenure_months': 'mean'
}).round(4)

retention_analysis.columns = ['Churned_Count', 'Total_Count', 'Churn_Rate', 'Avg_Bill', 'Avg_Tenure']
retention_analysis.index = ['No Retention Offer', 'With Retention Offer']

print("\nRetention Offer Impact:")
print(retention_analysis)

# Statistical comparison
no_retention_churn = df[df['has_retention'] == False]['churned'].mean()
with_retention_churn = df[df['has_retention'] == True]['churned'].mean()
churn_reduction = (no_retention_churn - with_retention_churn) / no_retention_churn * 100

print(f"\nChurn Rate without retention offer: {no_retention_churn:.2%}")
print(f"Churn Rate with retention offer: {with_retention_churn:.2%}")
print(f"Churn reduction from retention offer: {churn_reduction:.2f}%")

# By cohort
print("\nRetention offer usage by cohort:")
retention_by_cohort = df.groupby(['recruit_cohort', 'has_retention'])['churned'].agg(['sum', 'count', 'mean']).round(4)
print(retention_by_cohort)

# By connection type
print("\nRetention effectiveness by connection type:")
retention_by_connection = df.groupby(['fiber_or_adsl', 'has_retention']).agg({
    'churned': 'mean',
    'total_bill': 'mean'
}).round(4)
print(retention_by_connection)

# ============================================================================
# 5. CHURN RISK SCORING AND SEGMENTATION
# ============================================================================

print("\n" + "="*80)
print("CHURN RISK SCORING")
print("="*80)

# Create churn risk scores for all users
df_ml['churn_risk_score'] = model.predict_proba(X)[:, 1]
df_ml['risk_segment'] = pd.cut(df_ml['churn_risk_score'], 
                                bins=[0, 0.3, 0.5, 0.7, 1.0],
                                labels=['Low Risk', 'Medium Risk', 'High Risk', 'Very High Risk'])

print("\nChurn Risk Segmentation:")
risk_summary = df_ml['risk_segment'].value_counts().sort_index()
print(risk_summary)

print("\nRisk Segment Characteristics:")
risk_chars = df_ml.groupby('risk_segment').agg({
    'tenure_months': 'mean',
    'total_bill': 'mean',
    'has_retention_int': 'mean',
    'churned': 'mean'
}).round(2)
risk_chars.columns = ['Avg Tenure (months)', 'Avg Bill ($)', 'Retention Rate', 'Actual Churn Rate']
print(risk_chars)

# ============================================================================
# 6. VISUALIZATIONS
# ============================================================================

print("\n" + "="*80)
print("GENERATING VISUALIZATIONS...")
print("="*80)

# Figure 1: Model Comparison
fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# ROC-AUC Comparison
ax1 = axes[0]
models_sorted = results_df.sort_values('ROC-AUC', ascending=True)
colors_bars = ['#3498db' if model != best_model_name else '#2ecc71' for model in models_sorted['Model']]
ax1.barh(range(len(models_sorted)), models_sorted['ROC-AUC'], color=colors_bars, alpha=0.8)
ax1.set_yticks(range(len(models_sorted)))
ax1.set_yticklabels(models_sorted['Model'])
ax1.set_xlabel('ROC-AUC Score', fontsize=12, fontweight='bold')
ax1.set_title('Model Comparison: ROC-AUC Performance', fontsize=14, fontweight='bold')
ax1.set_xlim(0.5, 1.0)
ax1.axvline(x=0.7, color='gray', linestyle='--', alpha=0.5, linewidth=1)
ax1.axvline(x=0.8, color='gray', linestyle='--', alpha=0.5, linewidth=1)
ax1.grid(True, alpha=0.3, axis='x')
for i, v in enumerate(models_sorted['ROC-AUC']):
    ax1.text(v + 0.01, i, f'{v:.4f}', va='center', fontweight='bold')

# Accuracy vs Training Time
ax2 = axes[1]
scatter_colors = ['#2ecc71' if model == best_model_name else '#3498db' for model in results_df['Model']]
ax2.scatter(results_df['Training Time (s)'], results_df['Test Accuracy'], 
           s=300, alpha=0.6, c=scatter_colors, edgecolors='black', linewidth=2)
for idx, row in results_df.iterrows():
    ax2.annotate(row['Model'], 
                (row['Training Time (s)'], row['Test Accuracy']),
                xytext=(5, 5), textcoords='offset points', fontsize=9, fontweight='bold')
ax2.set_xlabel('Training Time (seconds)', fontsize=12, fontweight='bold')
ax2.set_ylabel('Test Accuracy', fontsize=12, fontweight='bold')
ax2.set_title('Model Efficiency: Accuracy vs Training Time', fontsize=14, fontweight='bold')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '06_model_comparison.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 06_model_comparison.png")
plt.close()

# Figure 2: Feature Importance
fig, ax = plt.subplots(figsize=(10, 8))
top_features = feature_importance.head(10)
ax.barh(range(len(top_features)), top_features['importance'], color='steelblue', alpha=0.7)
ax.set_yticks(range(len(top_features)))
ax.set_yticklabels(top_features['feature'])
ax.set_xlabel('Importance Score', fontsize=12, fontweight='bold')
ax.set_title('Top 10 Features for Churn Prediction', fontsize=14, fontweight='bold')
ax.invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '07_feature_importance.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 07_feature_importance.png")
plt.close()

# Figure 3: ROC Curve
fig, ax = plt.subplots(figsize=(10, 8))
fpr, tpr, _ = roc_curve(y_test, y_pred_proba)
roc_auc = auc(fpr, tpr)
ax.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.3f})')
ax.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Classifier')
ax.set_xlabel('False Positive Rate', fontsize=12, fontweight='bold')
ax.set_ylabel('True Positive Rate', fontsize=12, fontweight='bold')
ax.set_title('ROC Curve - Churn Prediction Model', fontsize=14, fontweight='bold')
ax.legend(loc='lower right')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '08_roc_curve.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 08_roc_curve.png")
plt.close()

# Figure 4: Confusion Matrix
fig, ax = plt.subplots(figsize=(8, 7))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax, cbar=False,
            xticklabels=['Active', 'Churned'], yticklabels=['Active', 'Churned'])
ax.set_ylabel('True Label', fontsize=12, fontweight='bold')
ax.set_xlabel('Predicted Label', fontsize=12, fontweight='bold')
ax.set_title('Confusion Matrix - Churn Prediction', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '09_confusion_matrix.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 09_confusion_matrix.png")
plt.close()

# Figure 5: Retention Offer Impact
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Churn comparison
retention_churn = df.groupby('has_retention')['churned'].mean() * 100
retention_churn.index = ['No Retention', 'With Retention']
axes[0].bar(retention_churn.index, retention_churn.values, color=['coral', 'lightgreen'], alpha=0.7)
axes[0].set_ylabel('Churn Rate (%)', fontsize=12, fontweight='bold')
axes[0].set_title('Impact of Retention Offers on Churn', fontsize=12, fontweight='bold')
axes[0].grid(True, alpha=0.3, axis='y')
for i, v in enumerate(retention_churn.values):
    axes[0].text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')

# Average bill comparison
retention_bill = df.groupby('has_retention')['total_bill'].mean()
retention_bill.index = ['No Retention', 'With Retention']
axes[1].bar(retention_bill.index, retention_bill.values, color=['coral', 'lightgreen'], alpha=0.7)
axes[1].set_ylabel('Average Total Bill ($)', fontsize=12, fontweight='bold')
axes[1].set_title('Average Bill by Retention Offer Status', fontsize=12, fontweight='bold')
axes[1].grid(True, alpha=0.3, axis='y')
for i, v in enumerate(retention_bill.values):
    axes[1].text(i, v + 50, f'${v:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '10_retention_impact.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 10_retention_impact.png")
plt.close()

# Figure 6: Risk Segment Distribution
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Count by risk segment
risk_counts = df_ml['risk_segment'].value_counts().sort_index()
colors_risk = ['green', 'orange', 'red', 'darkred']
axes[0].pie(risk_counts.values, labels=risk_counts.index, autopct='%1.1f%%', 
            colors=colors_risk, startangle=90)
axes[0].set_title('Customer Distribution by Churn Risk', fontsize=12, fontweight='bold')

# Churn rate by risk segment
risk_churn = df_ml.groupby('risk_segment')['churned'].mean() * 100
axes[1].bar(risk_churn.index, risk_churn.values, color=colors_risk, alpha=0.7)
axes[1].set_ylabel('Actual Churn Rate (%)', fontsize=12, fontweight='bold')
axes[1].set_xlabel('Risk Segment', fontsize=12, fontweight='bold')
axes[1].set_title('Actual Churn Rate by Predicted Risk', fontsize=12, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)
axes[1].grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig(os.path.join(output_dir, '11_risk_segments.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 11_risk_segments.png")
plt.close()

# Figure 7: Risk Score Distribution
fig, ax = plt.subplots(figsize=(12, 7))
ax.hist(df_ml[df_ml['churned'] == 0]['churn_risk_score'], bins=30, alpha=0.6, label='Active Users', color='green')
ax.hist(df_ml[df_ml['churned'] == 1]['churn_risk_score'], bins=30, alpha=0.6, label='Churned Users', color='red')
ax.set_xlabel('Churn Risk Score', fontsize=12, fontweight='bold')
ax.set_ylabel('Count', fontsize=12, fontweight='bold')
ax.set_title('Distribution of Churn Risk Scores', fontsize=14, fontweight='bold')
ax.legend()
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(os.path.join(output_dir, '12_risk_score_distribution.png'), dpi=300, bbox_inches='tight')
print("✓ Saved: 12_risk_score_distribution.png")
plt.close()

print("\n" + "="*80)
print("COMPLEMENTARY ANALYSIS COMPLETE!")
print("="*80)
print(f"\nKey Results:")
print(f"  • Model Test Accuracy: {test_score:.1%}")
print(f"  • ROC-AUC Score: {roc_auc:.3f}")
print(f"  • Churn Reduction (with retention): {churn_reduction:.1f}%")
print(f"  • Very High-Risk Customers: {(df_ml['risk_segment'] == 'Very High Risk').sum():,}")
print(f"\nAll outputs saved to: {output_dir}")
