# NYC Crash Data Cleaning & Visualization

This project cleans and analyzes NYC motor vehicle collision data.
- Handles missing values, duplicates, and outliers
- Visualizes crashes by borough, injuries vs fatalities, and correlations
- Built with Python (Pandas, Matplotlib, Seaborn, Plotly)

## How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python main.py`
### Key Insights
- Brooklyn and Bronx have the highest crash counts.
- Peak crash hours are 8 AM and 5–6 PM.
- Injuries are far more common than fatalities.
- Driver inattention and failure to yield are top contributing factors.

### Crashes by Borough
![Crashes by Borough](figures/crashes_by_borough.png)
# 🍼 Fetal Health Classification Project

## 📌 Overview
This project analyzes the **Fetal Health dataset** using statistical summaries, visualizations, and machine learning models.  
The goal is to predict fetal health status (Normal, Suspect, Pathological) based on cardiotocogram features.

---

## 📂 Dataset
- **Source:** Fetal Health dataset (`fetal_health.csv`)
- **Rows:** ~2,000 samples
- **Features:** 21 clinical measurements (baseline value, accelerations, fetal movement, uterine contractions, decelerations, variability measures, histogram stats, etc.)
- **Target:** `fetal_health`  
  - `1` → Normal  
  - `2` → Suspect  
  - `3` → Pathological  

---


## ⚙️ Workflow
1. **Data Loading & Cleaning**
   - Handle missing values
   - Normalize continuous features
   - Encode target labels

2. **Exploratory Data Analysis (EDA)**
   - Statistical summaries
   - Class distribution
   - Correlation heatmap
   - Feature importance

3. **Modeling**
   - Train/test split
   - Random Forest Classifier
   - Evaluation with accuracy, precision, recall, F1‑score

4. **Visualization**
   - Distribution of fetal health classes
   - Correlation heatmap
   - Feature importance bar chart

---

## 📊 Key Visualizations
### Class Distribution
![Class Distribution](figures/class_distribution.png)

### Correlation Heatmap
![Correlation Heatmap](figures/correlation_heatmap.png)

### Feature Importance
![Feature Importance](figures/feature_importance.png)

---

## 📈 Results
- **Accuracy:** ~90% (Random Forest baseline)
- **Top Predictors:**  
  - Baseline value  
  - Accelerations  
  - Mean short‑term variability  
  - Histogram variance  

---

## 🧾 Insights
- Most samples are **Normal (class 1)**, with fewer Suspect and Pathological cases → dataset imbalance.  
- Variability measures and accelerations are strong indicators of fetal health.  
- Machine learning models can assist clinicians in early detection of abnormal fetal states.

---

## 🚀 How to Run
```bash
# Install dependencies
pip install -r requirements.txt

# Run EDA script
python EDA.py


