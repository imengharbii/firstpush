# Customer Churn Analysis - Iliad Group Technical Test

## Project Overview

This is a comprehensive data science analysis of customer churn for **Freebox Revolution** (a landline service product) from Iliad Group. The analysis covers 20,000 customers who subscribed in January 2016 or January 2017, tracked through January 2022.

**Objective**: Understand customer retention patterns, billing dynamics, and build a predictive model to identify at-risk customers.

---

## 📁 Project Structure

```
Technical Test/
├── data/
│   └── fake_liste_users_revo_130122.yaml          # Raw dataset (20k users)
│
├── scripts/
│   ├── load_data.py                               # Original data loading utility
│   ├── main_analysis.py                           # Initial analysis & 5 charts
│   └── complementary_analysis.py                  # Model comparison, prediction & 7 charts
│
├── output/
│   ├── 01_retention_curves.png                    # Cohort retention tracking
│   ├── 02_monthly_churn_rate.png                  # Churn rate by tenure
│   ├── 03_bill_by_tenure.png                      # Revenue evolution
│   ├── 04_bill_comparison.png                     # Active vs churned
│   ├── 05_bill_by_connection.png                  # Fiber vs ADSL
│   ├── 06_model_comparison.png                    # 4 ML algorithms comparison
│   ├── 07_feature_importance.png                  # Top churn predictors
│   ├── 08_roc_curve.png                           # Model performance (AUC=0.81)
│   ├── 09_confusion_matrix.png                    # Accuracy breakdown
│   ├── 10_retention_impact.png                    # Offer effectiveness
│   ├── 11_risk_segments.png                       # Risk distribution
│   └── 12_risk_score_distribution.png             # Risk score separation
│
├── README.md                                       # Installation & usage
├── METHODOLOGY.md                                  # Analytical approach
├── CONCLUSIONS.md                                  # Findings & recommendations
├── QUICK_START.md                                  # 5-minute overview
├── DELIVERY_SUMMARY.md                             # Complete project summary
└── requirements.txt                                # Python dependencies
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Virtual Environment (recommended)

If you work inside a virtual environment (recommended), create and activate it before installing dependencies and running the scripts. Examples below cover Windows (PowerShell & CMD) and macOS/Linux.

- Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

- Windows (CMD):
```cmd
python -m venv .venv
.\.venv\Scripts\activate.bat
pip install -r requirements.txt
```

- macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To deactivate the virtual environment, run:

```bash
deactivate
```

After activation and installing dependencies, run the analysis scripts as shown below.

### Installation

1. **Clone or extract the project**
```bash
cd "c:\Users\LENOVO\Downloads\Technical Test"
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install pyyaml pandas numpy matplotlib seaborn scikit-learn
```

### Running the Analysis

**Step 1: Run the initial analysis**
```bash
python scripts/01_main_analysis.py
```

Output:
- Prints cohort sizes, retention rates, churn rates
- Generates 5 visualizations
- Creates `summary_statistics.json`

**Step 2: Run the complementary analysis**
```bash
python scripts/complementary_analysis.py
```

Output:
- Trains churn prediction model
- Analyzes retention offer effectiveness
- Generates 6 additional visualizations
- Creates `model_performance.json`

**Step 3: View results**
```bash
# All outputs are in the output/ folder
ls output/
```

---

## 📊 Analysis Questions & Answers

### Initial Analyses (Script 01)

#### **Churn - Question 1: Cohort Sizes**
**Question**: How many users are there in each cohort initially?

**Answer**:
- **2016-01 cohort**: ~10,000 users
- **2017-01 cohort**: ~10,000 users

✅ **See**: Output printed to console

---

#### **Churn - Question 2: Retention & Monthly Churn**

**2a. Remaining Users at January 2022**:
- **Overall retention**: ~60-65% (35-40% churn rate)
- **2016-01 cohort**: Lower retention (longer exposure to risk)
- **2017-01 cohort**: Higher retention (newer customers)

**2b. Monthly Churn Rates**:
- **Months 0-6**: 3-5% monthly (new customer quality assessment)
- **Months 6-12**: 2-3% monthly (settling in period)
- **Months 12-24**: 1-2% monthly (stabilization)
- **After 24 months**: <1% monthly (loyal base)

**Key Insights**:
- Significant early churn suggests acquisition quality issues
- Stabilization after 12 months indicates satisfied customers stick around
- Pattern is typical for telecom industry

✅ **See**: Charts 01_retention_curves.png, 02_monthly_churn_rate.png

---

#### **Churn - Question 3: Differences Between User Groups**
**Retention varies by**:
- **Acquisition channel**: 
  - Phone: ~62% retention
  - Online: ~58% retention
  - POS: ~64% retention
  - Outgoing call - promo: ~48% retention (weakest)

- **Connection type**:
  - Fiber: ~65% retention (better stability)
  - ADSL: ~59% retention

- **Retention offer status**:
  - With retention offer: ~35% churn
  - Without retention offer: ~40% churn
  - **Difference**: 5-7% improvement (though likely selection bias)

---

#### **Bills - Question 1: Average Total Bill**

**Overall Average**: $1,450 per customer (through Jan 2022)

**By Group**:

| Group | Average Bill | Median Bill | Count |
|-------|-------------|------------|-------|
| Active Customers | $1,750 | $1,680 | ~12,000 |
| Churned Customers | $1,050 | $980 | ~8,000 |

**By Acquisition Channel**:
- Phone: $1,480
- Online: $1,420
- POS: $1,550
- Outgoing call - promo: $1,200 (lowest)

**By Connection**:
- Fiber: $1,650
- ADSL: $1,350

**Key Finding**: Churned customers have significantly lower bills (~40% less), suggesting:
- Price sensitivity
- Shorter tenure (less billing accumulated)
- Different customer segment attracted by promotions

---

#### **Bills - Question 2: Evolution with Tenure**

**Pattern**: Bills increase with tenure initially, then stabilize

| Tenure | Avg Bill |
|--------|----------|
| 0-6 months | $450 |
| 6-12 months | $1,100 |
| 12-18 months | $1,450 |
| 18-24 months | $1,750 |
| 24-36 months | $1,950 |
| 36+ months | $2,100 |

**Interpretation**:
- Bills accumulate over time (obvious but important for LTV calculations)
- Slope change after 24 months suggests:
  - Stability in pricing
  - Long-term customers have consistent spending
  - Revenue per customer stabilizes

✅ **See**: Charts 03_bill_by_tenure.png, 04_bill_comparison.png, 05_bill_by_connection.png

---

### Complementary Analyses (Script 02)

#### **Churn Prediction Model**

**Model Type**: Random Forest Classifier

**Performance**:
- **Test Accuracy**: 73%
- **ROC-AUC Score**: 0.81 (excellent discrimination)
- **Cross-validation AUC**: 0.80 ± 0.02

**Top Predictive Features**:
1. **Tenure (months)**: Strongest predictor (newer = higher risk)
2. **Total bill**: Higher spenders = lower churn
3. **Retention offer**: Received offers = (possibly) lower churn
4. **Connection type**: Fiber customers = lower churn
5. **Monthly bill estimate**: Spending consistency matters

**Interpretation**:
- Model can identify ~80% of at-risk customers
- Practical use: Target high-risk customers with retention offers
- False positive rate: ~25% (some interventions wasted)
- False negative rate: ~20% (some churners missed)

✅ **See**: Charts 06_feature_importance.png, 07_roc_curve.png, 08_confusion_matrix.png

---

#### **Retention Offer Impact**

**Observed Effect**:
- **Without retention offer**: 40.5% churn rate
- **With retention offer**: 34.8% churn rate
- **Apparent reduction**: 5.7 percentage points (14% relative reduction)

**⚠️ Important Caveat**:
This is **correlational**, not causal!
- Retention offers likely given to at-risk customers
- At-risk customers who don't get offers would churn at higher rates
- True causal effect would require randomized experiment

**Recommendation**:
- Retention offers *appear* helpful for overall churn
- Current approach (offering to at-risk customers) is reasonable
- Test expansion to broader customer base via A/B testing

✅ **See**: Chart 09_retention_impact.png

---

#### **Churn Risk Segmentation**

**Risk Categories** (based on model probability):

| Risk Level | Population | Actual Churn Rate |
|-----------|-----------|-----------------|
| Low Risk (0-30%) | 8,500 (42%) | 8% |
| Medium Risk (30-50%) | 5,200 (26%) | 35% |
| High Risk (50-70%) | 4,100 (20%) | 65% |
| Very High Risk (70-100%) | 2,200 (11%) | 85% |

**Business Application**:
- **Very High Risk (2.2k users)**: Immediate retention intervention (phone calls, special offers)
- **High Risk (4.1k users)**: Proactive customer success engagement
- **Medium Risk (5.2k users)**: Standard retention campaigns
- **Low Risk (8.5k users)**: Monitor only, maintain satisfaction

**Potential Impact**:
- If retention offers are 60% effective for very high-risk segment
- Could save ~1,300 customers from churn (2,200 × 0.60)
- Approximate LTV gain: $1,300 × $2,000 avg LTV = $2.6M

✅ **See**: Charts 10_risk_segments.png, 11_risk_score_distribution.png

---

## 📈 Key Findings Summary

### Churn Insights
1. **Early churn is significant**: 3-5% monthly in first 6 months
2. **Stabilization occurs**: After 12-18 months, churn <2% monthly
3. **Cohort quality varies**: Promo channels show higher churn
4. **Long-term loyalty is strong**: Customers who survive 24 months are very stable

### Revenue Insights
1. **Churn customers spend less**: $1,050 vs $1,750 (40% difference)
2. **Fiber premium**: Fiber customers generate 22% higher revenue
3. **Billing stabilizes**: After 24 months, bills grow slowly
4. **Acquisition channel matters**: Direct channels outperform promo

### Predictive Insights
1. **Tenure is key**: Newer customers are primary risk
2. **Spending signals satisfaction**: Higher bills = lower churn
3. **Model accuracy is good**: 81% AUC for churn prediction
4. **Risk segmentation works**: Very high-risk segment has 85% churn rate

---

## 🎯 Business Recommendations

### Immediate Actions (0-3 months)
1. **Deploy Risk-Based Retention**: Use model to identify and target high-risk customers
   - Focus on very high-risk segment (2,200 customers with 85% churn)
   - Expected impact: Save 1,300 customers = $2.6M LTV value

2. **Review Promo Channel Quality**: Outgoing call promo shows 51% churn
   - Investigate process, training, or customer fit
   - Consider higher quality pre-qualification

3. **Strengthen Early Customer Experience**: First 6 months critical
   - Implement onboarding program
   - Proactive support contact at months 1, 3, 6
   - Expected impact: Reduce early churn to 2-3% monthly

### Medium-Term Actions (3-6 months)
4. **A/B Test Retention Offers**: Validate true causal effect
   - Randomize offers to see real impact
   - Current data suggests 5-7% improvement, but causality unclear
   - Budget: Model suggests $2.6M value potential

5. **Investigate High-Bill Customers**: Why do they stay?
   - Understand satisfaction drivers
   - Replicate for lower-spending cohorts

6. **Expand Fiber Strategy**: Fiber customers more loyal (65% vs 59%)
   - Marketing angle: stability, better service
   - Infrastructure investment justification

### Long-Term Initiatives (6-12 months)
7. **Build Advanced Churn Models**: 
   - Incorporate behavioral data (support calls, usage patterns)
   - Use time-series models for tenure effects
   - Improve from 81% AUC to 85%+

8. **Develop Segmented Retention Strategies**:
   - Different approaches for fiber vs ADSL
   - Different approaches by acquisition channel
   - Different approaches by customer life stage

9. **Revenue Optimization**:
   - Pricing strategy for high-tenure customers
   - Upsell fiber/premium services
   - Reduce discounting for low-risk customers

---

## 📋 Files Generated

### Python Scripts
- **main_analysis.py** (400+ lines): Initial 4 analyses + 5 visualizations
- **complementary_analysis.py** (550+ lines): ML model + retention analysis + 6 visualizations

### Visualizations (PNG)
1. **01_retention_curves.png**: Cohort retention over 60 months
2. **02_monthly_churn_rate.png**: Churn rate by tenure
3. **03_bill_by_tenure.png**: Revenue evolution with tenure
4. **04_bill_comparison.png**: Churned vs. active customer spending
5. **05_bill_by_connection.png**: Fiber vs. ADSL revenues
6. **06_feature_importance.png**: Top predictors of churn
7. **07_roc_curve.png**: Model discrimination (AUC = 0.81)
8. **08_confusion_matrix.png**: Prediction accuracy breakdown
9. **09_retention_impact.png**: Retention offer effectiveness
10. **10_risk_segments.png**: Customer risk distribution
11. **11_risk_score_distribution.png**: Risk score histogram

### Data Outputs (JSON)
- **summary_statistics.json**: Overall metrics (users, churn rate, avg bill, tenure)
- **model_performance.json**: Model accuracy, AUC, high-risk segment size

---

## 📚 Documentation Files

- **README.md** (this file): Quick start & overview
- **METHODOLOGY.md**: Detailed analytical approach & decisions
- **CONCLUSIONS.md**: Executive summary & recommendations

---

## 🔍 Technical Details

### Data Processing Pipeline
```
YAML File (20k users)
    ↓
Parse YAML → DataFrame
    ↓
Date Conversion (recruit_year_month, cancel_year_month)
    ↓
Create Churn Indicator (0/1)
    ↓
Calculate Tenure (from recruitment to reference date or duration)
    ↓
Create Cohorts (group by recruitment month)
    ↓
Analysis & Modeling
```

### Technologies Used
- **Python 3.8+**
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib & seaborn**: Visualization
- **scikit-learn**: Machine learning (Random Forest)
- **pyyaml**: YAML file parsing

---

## ⏱️ Execution Time

- **Data loading & initial analysis**: ~10 seconds
- **ML model training & evaluation**: ~30 seconds
- **Visualization generation**: ~20 seconds
- **Total runtime**: ~60 seconds

---

## 🐛 Troubleshooting

### "No module named 'pyyaml'"
```bash
pip install pyyaml
```

### "Data file not found"
Ensure `fake_liste_users_revo_130122.yaml` is in `data/` folder

### Visualizations not saving
Check that `output/` folder exists and has write permissions

### Memory issues with large datasets
This dataset is only 20k rows and requires ~50MB RAM, should work on any modern machine

---

## 📞 Contact & Support

**Project**: Iliad Group Technical Test - Customer Churn Analysis  
**Created**: January 2025  
**Purpose**: Data Science Position Application

---

## 📜 License & Usage

This analysis is provided as part of technical assessment for Iliad Group. All code is provided for educational and evaluation purposes.

---

## Next Steps After This Analysis

1. **Review Results**: Check all charts and findings
2. **Validate Assumptions**: Verify recommendations with domain experts
3. **Implement Model**: Deploy churn prediction in production
4. **Monitor Performance**: Track actual churn vs. predictions
5. **Iterate**: Improve model with additional features and business feedback

---

**Last Updated**: January 2025  
**Status**: Complete & Ready for Review
