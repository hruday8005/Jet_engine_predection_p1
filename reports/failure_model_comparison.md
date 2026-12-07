# JetGuard Phase 2: Supervised Failure Prediction Model Report

**Target:** Impending Failure Prediction ($N=30$ cycles threshold)  
**Dataset:** NASA C-MAPSS FD003 (24,720 flight cycles, 100 complete engine trajectories)  
**Partitioning:** Strict Engine Unit ID Split (70 Train / 15 Validation / 15 Test) — Zero Cross-Engine Leakage  
**Imbalance Treatment:** SMOTE applied strictly to training split + Balanced class weights  

---

## 1. Model Comparison Table (Hold-Out Test Engines)

| Classifier | Accuracy | Recall (Critical) | Precision | F1-Score | ROC-AUC | PR-AUC | False Alarm Rate | Avg Warning Lead |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Logistic Regression (Balanced) 🏆 (Champion)** | **96.1%** | **95.3%** | 80.1% | **0.8703** | **0.9936** | 0.9614 | 3.7% | **40.3 cyc** |
| **Random Forest Classifier** | **97.1%** | **91.4%** | 88.0% | **0.8966** | **0.9948** | 0.9698 | 2.0% | **33.1 cyc** |
| **HistGradientBoosting** | **97.2%** | **87.7%** | 91.1% | **0.8938** | **0.9951** | 0.9715 | 1.4% | **32.9 cyc** |
| **Deep Neural Network (MLP)** | **96.7%** | **85.4%** | 90.2% | **0.8773** | **0.9930** | 0.9542 | 1.5% | **33.4 cyc** |


---

## 2. Honest Labeling Statement
> [!IMPORTANT]
> Failure labels are derived from run-to-failure cycles (RUL $\le 30$ cycles). In aviation prognostics, this threshold defines the condition-based maintenance window before catastrophic wear reaches limit. These represent operational triage states rather than in-flight catastrophic teardowns.

---

## 3. Champion Model: Logistic Regression (Balanced)
* **Critical Recall:** 95.3% (Only 22 missed failure cycles out of 465)
* **ROC-AUC:** 0.9936
* **Advance Warning Time:** **40.3 flight cycles** advance warning before failure.
* **False Alarm Rate:** 3.7% on healthy normal cycles.
