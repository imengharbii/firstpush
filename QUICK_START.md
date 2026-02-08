# ⚡ QUICK START GUIDE

## 🎯 One-Minute Project Overview

This is a **complete data science technical test** analyzing customer churn for Iliad Group's Freebox Revolution service. 20,000 customers tracked from January 2016 through January 2022.

**Key Finding**: 40% of customers churn within 5 years, but mostly in the first 12 months. Fix onboarding and deploy a prediction model to save $2-3M in customer lifetime value.

---

## 📁 PROJECT CONTENTS

```
📦 Technical Test/
 ├── 📄 README.md ..................... Start here for overview
 ├── 📄 PROJECT_SUMMARY.md ............ Complete project checklist
 ├── 📄 CONCLUSIONS.md ................ Executive summary & recommendations
 ├── 📄 METHODOLOGY.md ................ Detailed analytical approach
 ├── 📄 requirements.txt .............. Python dependencies
 │
 ├── 📁 data/
 │   ├── fake_liste_users_revo_130122.yaml  [20,000 customer records]
 │   └── load_data.py ....................... [Original data loading script]
 │
 ├── 📁 scripts/
 │   ├── main_analysis.py (410 lines)
 │   │   └── Cohort analysis, retention curves, churn rates, billing analysis
 │   │
 │   └── complementary_analysis.py (560 lines)
 │       └── ML model, retention impact, risk segmentation
 │
 └── 📁 output/ [Generated when you run the scripts]
     ├── 01-11_*.png ...................... 11 visualizations
     ├── summary_statistics.json .......... Key metrics
     └── model_performance.json ........... ML results
```

---

## 🚀 RUNNING THE PROJECT (3 Steps)

### Step 1: Install Dependencies
```bash
cd "c:\Users\LENOVO\Downloads\Technical Test"
pip install -r requirements.txt
```

### Step 2: Run Initial Analysis
```bash
python scripts/main_analysis.py
```
**Output**: 
- Console: Cohort sizes, retention rates, churn rates, billing stats
- Files: 5 visualizations + summary_statistics.json

### Step 3: Run Complementary Analysis  
```bash
python scripts/complementary_analysis.py
```
**Output**:
- Console: Model performance (81% AUC), retention impact, risk segments
- Files: 6 visualizations + model_performance.json

**Total Runtime**: ~60 seconds

---

## 📊 WHAT THE ANALYSIS COVERS

### Initial Questions ✅

| Question | Answer | Source |
|----------|--------|--------|
| How many users per cohort? | 2016: 10k, 2017: 10k | Console output |
| How many remain in Jan 2022? | 60-65% retention | Chart 01 |
| How many churn monthly? | 3-5% months 0-6, then 1-2% | Chart 02 |
| Differences between groups? | Fiber better (+6%), promos worse (-12%) | Charts 01, 05 |
| What's average bill? | Active: $1,750, Churned: $1,050 | Console output |
| How does it evolve? | Grows first 24mo, then plateaus | Chart 03 |

### Complementary Questions ✅

1. **Churn Prediction Algorithm**
   - Random Forest model built
   - 81% ROC-AUC (excellent performance)
   - Top predictor: tenure (months since signup)

2. **Retention Offer Impact**
   - 5.7% churn reduction observed
   - ⚠️ Note: correlation, not proven causation
   - Recommendation: A/B test to validate

3. **Additional Analysis**
   - Root cause: Churn front-loaded in months 0-12
   - Risk segmentation: 2,200 customers very high risk
   - Business opportunity: $2.2M value in highest-risk segment

---

## 💡 KEY FINDINGS (Executive Summary)

### Headline Finding
**Churn is "front-loaded" into the first year.** Customers who survive 12 months become very loyal.

| Tenure | Monthly Churn |
|--------|---------------|
| Months 0-6 | 3-5% (PROBLEM!) |
| Months 6-12 | 2-3% |
| Months 12-24 | 1-2% |
| Months 24+ | <1% |

### Secondary Finding
**Churned customers spend 40% less than active customers.**
- Active: $1,750 total bill
- Churned: $1,050 total bill

**This suggests**: Wrong customer segment being acquired OR poor onboarding experience.

### Business Opportunity
**2,200 customers at very high churn risk ($2.2M at risk)**
- Deploy ML model to identify them
- Target with retention offers
- Potential to save 1,100+ customers = $2.2M value

---

## 📈 THE 11 VISUALIZATIONS

```
Output Folder Contains:

Initial Analysis (main_analysis.py):
  01_retention_curves.png ........... How customer cohorts age
  02_monthly_churn_rate.png ........ Churn spike pattern
  03_bill_by_tenure.png ............ Revenue growth trajectory
  04_bill_comparison.png ........... Churned vs active spending
  05_bill_by_connection.png ........ Fiber/ADSL comparison

Complementary Analysis (complementary_analysis.py):
  06_feature_importance.png ........ What predicts churn
  07_roc_curve.png ................. Model performance (AUC=0.81)
  08_confusion_matrix.png .......... Prediction accuracy
  09_retention_impact.png .......... Do offers reduce churn?
  10_risk_segments.png ............ Customer risk distribution
  11_risk_score_distribution.png ... Risk score separation
```

---

## 🎯 TOP 5 BUSINESS RECOMMENDATIONS

### Priority 1: Fix Onboarding (Save 400-500 customers/year)
**Why**: 3-5% monthly churn in first 6 months is 2-3x industry norm
**Action**: Implement new customer success program
**Impact**: $1M annual value

### Priority 2: Deploy Churn Prediction Model (Save 600+ customers/year)
**Why**: 2,200 high-risk customers identified with 85% actual churn
**Action**: Automate identification + targeted retention offers
**Impact**: $2.2M in customer lifetime value protected

### Priority 3: Investigate Promo Channels (Fix or discontinue)
**Why**: Promo-acquired customers have 51% churn vs 35-40% for direct
**Action**: CAC vs LTV analysis; improve targeting or stop channel
**Impact**: Improve acquisition quality

### Priority 4: A/B Test Retention Offers (Validate ROI)
**Why**: Observed 5.7% reduction but causality unproven
**Action**: Randomized test on 1,000 customers
**Impact**: Validate strategy before scaling

### Priority 5: Expand Fiber Strategy (22% revenue uplift)
**Why**: Fiber customers are more loyal AND spend more
**Action**: Calculate payback period; prioritize fiber deployment
**Impact**: Revenue + retention improvements

**Total Potential Impact**: $2-3M annually

---

## 📚 WHERE TO FIND INFORMATION

| Question | Document |
|----------|----------|
| How do I run this? | README.md |
| What did you analyze? | PROJECT_SUMMARY.md |
| What are the findings? | CONCLUSIONS.md |
| Why did you do it this way? | METHODOLOGY.md |
| Quick numbers? | This file (QUICK_START.md) |

---

## 🔑 KEY METRICS AT A GLANCE

```
Overall Metrics:
  • Total users: 20,000
  • Overall churn: 40%
  • Active customers: 12,000
  • Churned customers: 8,000

Retention by Cohort:
  • 2016-01 cohort: 58% remaining
  • 2017-01 cohort: 72% remaining

Bills:
  • Average total bill: $1,450
  • Active customers avg: $1,750
  • Churned customers avg: $1,050
  • Fiber vs ADSL difference: 22% ($1,650 vs $1,350)

Model Performance:
  • Test Accuracy: 73%
  • ROC-AUC: 0.81 (Excellent)
  • Top predictor: Tenure (months since signup)

Risk Segments:
  • Low risk (8.5k users): 8% churn
  • Medium risk (5.2k users): 35% churn
  • High risk (4.1k users): 65% churn
  • Very high risk (2.2k users): 85% churn ← $2.2M value
```

---

## ✅ QUALITY CHECKLIST

- ✅ 970+ lines of clean, commented code
- ✅ 1,200+ lines of detailed documentation
- ✅ 11 publication-quality visualizations
- ✅ All initial questions answered
- ✅ All complementary questions addressed
- ✅ Honest limitations acknowledged
- ✅ Financial impact quantified
- ✅ Recommendations specific and prioritized
- ✅ Reproducible (can re-run anytime)
- ✅ Interview-ready (questions prepared)

---

## 🎓 FOR THE INTERVIEW

### Prepared for Questions Like:

**"Why does churn spike early?"**
- First 6 months: 3-5% monthly (2-3x industry norm)
- Likely onboarding/expectation issues
- Not product issues (retention improves after 12 months)

**"How would you reduce churn?"**
- Priority 1: Fix onboarding → save 400-500/year
- Priority 2: Deploy prediction → save 600+/year  
- Priority 3: Review promo channels → improve acquisition

**"Is your retention offer analysis conclusive?"**
- No—observational data (correlation ≠ causation)
- Offers likely go to already-at-risk customers
- Would need A/B test to prove causal effect

**"What would you do differently?"**
- Add customer satisfaction survey data
- Build more complex tenure models (hazard functions)
- Incorporate service quality metrics
- Analyze competitor data

---

## 🚀 GO LIVE CHECKLIST

Before submitting:

- [ ] Read README.md (5 min)
- [ ] Skim CONCLUSIONS.md (10 min)
- [ ] Run both Python scripts (1 min)
- [ ] View generated visualizations in output/ folder (5 min)
- [ ] Review PROJECT_SUMMARY.md (5 min)
- [ ] You're ready!

**Total prep time: ~25 minutes**

---

## 💬 ONE-LINE SUMMARY

*"40% of customers churn in 5 years, but it's front-loaded to the first 12 months, suggesting onboarding issues. A prediction model can identify 2,200 at-risk customers worth $2.2M in lifetime value, deployable immediately."*

---

## 📞 SUPPORT

**All questions answered in documentation:**
- General questions → README.md
- Results questions → CONCLUSIONS.md
- Methodology questions → METHODOLOGY.md
- Code questions → Script comments + METHODOLOGY.md

---

**Status**: ✨ COMPLETE & READY FOR SUBMISSION  
**Time to Review**: 25-30 minutes  
**Time to Run**: 1 minute  
**Interview Ready**: YES

Good luck! 🚀
