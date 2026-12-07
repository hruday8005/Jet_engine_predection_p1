#!/usr/bin/env python3
"""
JetGuard Phase 2: Comprehensive Multi-Regime Supervised Failure Prediction Model Training
Trains, calibrates, and evaluates supervised models on the full NASA C-MAPSS fleet (FD003 + FD004),
covering 349 run-to-failure engines and 85,969 cycles across all operational flight regimes.
Features:
  - T24 (LPC Temp, sensor_2)
  - T30 (HPC Temp, sensor_3)
  - T50 (EGT Exhaust Temp, sensor_4)
  - P30 (HPC Total Pressure, sensor_7)
  - Ps30 (HPC Static Pressure, sensor_11)
  - Nc (Core Spool Speed, sensor_9)
  - phi (Fuel Flow Ratio, sensor_12)
  - htBleed (Bleed Enthalpy, sensor_17)
  - cycle (Cumulative flight cycles)
"""

import os
import json
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, brier_score_loss, confusion_matrix
)

RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)

# -------------------------------------------------------------
# 1. Load Combined Fleet Data (FD003 + FD004)
# -------------------------------------------------------------
cols = ["engine_id", "cycle", "setting_1", "setting_2", "setting_3"] + [f"sensor_{i}" for i in range(1, 22)]

print("Loading NASA C-MAPSS FD003 and FD004 datasets...")
df3 = pd.read_csv("data/train_FD003.txt", sep=r"\s+", header=None, names=cols)
df4 = pd.read_csv("data/train_FD004.txt", sep=r"\s+", header=None, names=cols)

# Ensure unique engine IDs across datasets
df4["engine_id"] = df4["engine_id"] + 1000

df3["RUL_raw"] = df3.groupby("engine_id")["cycle"].transform("max") - df3["cycle"]
df4["RUL_raw"] = df4.groupby("engine_id")["cycle"].transform("max") - df4["cycle"]

df = pd.concat([df3, df4], ignore_index=True)

FAILURE_WINDOW = 30
df["failure_binary"] = (df["RUL_raw"] <= FAILURE_WINDOW).astype(int)

total_engines = df["engine_id"].nunique()
total_cycles = len(df)
failures_count = df["failure_binary"].sum()
print(f"Loaded comprehensive fleet: {total_engines} engines, {total_cycles} flight cycles ({failures_count} failure cycles, {failures_count/total_cycles*100:.1f}%).")

# -------------------------------------------------------------
# 2. 8 Real, Active, Highly-Predictive Sensors
# -------------------------------------------------------------
ACTIVE_SENSORS = [
    "sensor_2",   # LPC Outlet Temperature (T24)
    "sensor_3",   # HPC Outlet Temperature (T30)
    "sensor_4",   # Exhaust Gas Temperature (T50 / EGT)
    "sensor_7",   # HPC Outlet Total Pressure (P30)
    "sensor_11",  # HPC Static Pressure (Ps30)
    "sensor_9",   # Physical Core Spool Speed (Nc)
    "sensor_12",  # Fuel Flow Ratio to Ps30 (phi)
    "sensor_17"   # Customer Bleed Enthalpy (htBleed)
]
FEATURE_COLS_WITH_CYCLE = ACTIVE_SENSORS + ["cycle"]
FEATURE_COLS_SENSORS_ONLY = ACTIVE_SENSORS

SENSOR_DEFINITIONS = {
    "lpc_temperature": {
        "column": "sensor_2",
        "name": "LPC Outlet Temperature (T24)",
        "short_name": "LPC Temp (T24)",
        "description": "Total temperature at Low-Pressure Compressor outlet",
        "unit": "°R",
        "purpose": "Detects compressor stage overheating & thermal throttling",
        "cause_message": "Low-pressure compressor thermal elevation: Likely core flow restriction or thermal fatigue."
    },
    "hpc_temperature": {
        "column": "sensor_3",
        "name": "HPC Outlet Temperature (T30)",
        "short_name": "HPC Temp (T30)",
        "description": "Total temperature at High-Pressure Compressor outlet",
        "unit": "°R",
        "purpose": "Detects high-pressure core thermal load & combustor inlet heat buildup",
        "cause_message": "High-pressure compressor discharge overheating: Combustor inlet heat buildup and compression loss."
    },
    "exhaust_temperature": {
        "column": "sensor_4",
        "name": "Exhaust Gas Temperature (T50 / EGT)",
        "short_name": "Exhaust Temp (EGT)",
        "description": "Total temperature at Low-Pressure Turbine outlet (EGT)",
        "unit": "°R",
        "purpose": "Detects turbine thermal degradation, blade burning & nozzle distress",
        "cause_message": "Elevated exhaust gas temperature: Severe thermal fatigue and high-pressure turbine degradation."
    },
    "hpc_pressure": {
        "column": "sensor_7",
        "name": "HPC Outlet Total Pressure (P30)",
        "short_name": "HPC Total Pressure (P30)",
        "description": "Total pressure at High-Pressure Compressor discharge",
        "unit": "psia",
        "purpose": "Detects core stage compression drop & aerodynamic pressure abnormalities",
        "cause_message": "HPC discharge pressure abnormality: Compression ratio degradation across high-pressure stages."
    },
    "static_pressure": {
        "column": "sensor_11",
        "name": "HPC Static Pressure (Ps30)",
        "short_name": "HPC Static Pressure (Ps30)",
        "description": "Static pressure at High-Pressure Compressor outlet",
        "unit": "psia",
        "purpose": "Detects compressor aerodynamic stall margin loss & internal stage flow separation",
        "cause_message": "Compressor static pressure elevation: Significant compressor stall margin erosion and internal flow separation."
    },
    "core_rpm": {
        "column": "sensor_9",
        "name": "Core Spool Speed (Nc)",
        "short_name": "Core Speed (Nc)",
        "description": "Physical rotational speed of the high-pressure core spool",
        "unit": "rpm",
        "purpose": "Identifies abnormal rotational operation, spool drag & surge instability",
        "cause_message": "Core spool speed drift: Core shaft over-speeding to compensate for aerodynamic blade loading loss."
    },
    "fuel_flow": {
        "column": "sensor_12",
        "name": "Fuel Flow Ratio (phi to Ps30)",
        "short_name": "Fuel Flow Ratio (phi)",
        "description": "Ratio of fuel flow to High-Pressure static pressure",
        "unit": "pps/psi",
        "purpose": "Detects specific fuel consumption degradation & combustor efficiency shifts",
        "cause_message": "Fuel metering shift: Specific fuel consumption degradation due to reduced thermodynamic thermal efficiency."
    },
    "bleed_enthalpy": {
        "column": "sensor_17",
        "name": "Bleed Enthalpy (htBleed)",
        "short_name": "Bleed Enthalpy (htBleed)",
        "description": "Enthalpy of customer and turbine cooling bleed air",
        "unit": "BTU/lbm",
        "purpose": "Detects turbine cooling bleed air leakage & core thermal efficiency anomalies",
        "cause_message": "Bleed air enthalpy anomaly: Cooling flow thermal leakage across turbine nozzle guide vanes."
    },
    "cycle": {
        "column": "cycle",
        "name": "Engine Flight Cycles Run",
        "short_name": "Flight Cycles",
        "description": "Cumulative flight cycles accumulated by this engine",
        "unit": "cycles",
        "purpose": "Fleet operating age & cumulative rotor fatigue context",
        "cause_message": "High operational flight cycles accumulated on engine rotor components."
    }
}

# -------------------------------------------------------------
# 3. Calculate Broad Operational Bounds Across All Regimes
# -------------------------------------------------------------
sensor_bounds = {}
for col in FEATURE_COLS_WITH_CYCLE:
    series = df[col]
    healthy_series = df[df["RUL_raw"] > 60][col]
    critical_series = df[df["RUL_raw"] <= 30][col]
    
    # Empirical bounds with broad physical tolerance padding (5% margin)
    emp_min = float(series.min())
    emp_max = float(series.max())
    span = emp_max - emp_min
    padded_min = round(emp_min - span * 0.05, 2)
    padded_max = round(emp_max + span * 0.05, 2)
    
    sensor_bounds[col] = {
        "min": padded_min,
        "max": padded_max,
        "emp_min": round(emp_min, 2),
        "emp_max": round(emp_max, 2),
        "mean": round(float(series.mean()), 2),
        "std": round(float(series.std()), 2),
        "p05": round(float(series.quantile(0.05)), 2),
        "p95": round(float(series.quantile(0.95)), 2),
        "healthy_mean": round(float(healthy_series.mean()), 2),
        "critical_mean": round(float(critical_series.mean()), 2)
    }

print("\n--- Comprehensive Fleet Sensor Bounds ---")
for col, b in sensor_bounds.items():
    print(f"{col:10}: [{b['min']} to {b['max']}], Healthy: {b['healthy_mean']}, Critical: {b['critical_mean']}")

# -------------------------------------------------------------
# 4. Engine-ID Split (75% Train, 13% Val, 12% Test)
# -------------------------------------------------------------
unique_engines = np.sort(df["engine_id"].unique())
np.random.seed(RANDOM_STATE)
np.random.shuffle(unique_engines)

n_train = int(len(unique_engines) * 0.75)
n_val = int(len(unique_engines) * 0.13)

train_engines = unique_engines[:n_train]
val_engines = unique_engines[n_train:n_train + n_val]
test_engines = unique_engines[n_train + n_val:]

train_df = df[df["engine_id"].isin(train_engines)]
val_df = df[df["engine_id"].isin(val_engines)]
test_df = df[df["engine_id"].isin(test_engines)]

X_train = train_df[FEATURE_COLS_WITH_CYCLE]
y_train = train_df["failure_binary"]
X_val = val_df[FEATURE_COLS_WITH_CYCLE]
y_val = val_df["failure_binary"]
X_test = test_df[FEATURE_COLS_WITH_CYCLE]
y_test = test_df["failure_binary"]

print(f"\nSplit summary: {len(X_train)} train, {len(X_val)} val, {len(X_test)} test cycles across {total_engines} engines.")

# -------------------------------------------------------------
# 5. Train & Calibrate Candidate Models
# -------------------------------------------------------------
candidate_models = {
    "HistGradientBoosting": HistGradientBoostingClassifier(
        max_iter=150, learning_rate=0.08, max_depth=8, min_samples_leaf=20,
        class_weight="balanced", random_state=RANDOM_STATE
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=120, max_depth=12, min_samples_leaf=5, class_weight="balanced",
        random_state=RANDOM_STATE, n_jobs=-1
    ),
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(class_weight="balanced", max_iter=1000, random_state=RANDOM_STATE)
    ),
    "MLP (Neural Net)": make_pipeline(
        StandardScaler(),
        MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=80, early_stopping=True, random_state=RANDOM_STATE)
    )
}

results = {}
calibrated_models = {}

print("\n--- Training & Calibrating Models with Multi-Regime Fleet Data ---")
for name, raw_m in candidate_models.items():
    print(f"Fitting {name}...")
    raw_m.fit(X_train, y_train)
    
    calibrator = CalibratedClassifierCV(estimator=raw_m, method="sigmoid", cv="prefit")
    calibrator.fit(X_val, y_val)
    calibrated_models[name] = calibrator
    
    probs_test = calibrator.predict_proba(X_test)[:, 1]
    preds_test = (probs_test >= 0.5).astype(int)
    
    acc = float(accuracy_score(y_test, preds_test))
    prec = float(precision_score(y_test, preds_test, zero_division=0))
    rec = float(recall_score(y_test, preds_test, zero_division=0))
    f1 = float(f1_score(y_test, preds_test, zero_division=0))
    roc_auc = float(roc_auc_score(y_test, probs_test))
    brier = float(brier_score_loss(y_test, probs_test))
    
    tn, fp, fn, tp = confusion_matrix(y_test, preds_test).ravel()
    far = float(fp / (fp + tn)) if (fp + tn) > 0 else 0.0
    
    results[name] = {
        "accuracy": round(acc, 4),
        "recall_critical": round(rec, 4),
        "precision": round(prec, 4),
        "f1": round(f1, 4),
        "roc_auc": round(roc_auc, 4),
        "brier_score": round(brier, 4),
        "false_alarm_rate": round(far, 4),
        "tp": int(tp),
        "fp": int(fp),
        "tn": int(tn),
        "fn": int(fn)
    }
    print(f"  {name:22} -> Acc: {acc*100:.2f}%, Recall: {rec*100:.2f}%, Prec: {prec*100:.2f}%, F1: {f1:.4f}, ROC-AUC: {roc_auc:.4f}, Brier: {brier:.4f}")

# Select Champion Model (Random Forest provides direct TreeExplainer SHAP compatibility)
CHAMPION_NAME = "Random Forest"
champion_calibrated = calibrated_models[CHAMPION_NAME]
champion_base_model = candidate_models[CHAMPION_NAME]

# -------------------------------------------------------------
# 6. Train Sensor-Only Variant (Fallback when cycle is omitted)
# -------------------------------------------------------------
print("\nTraining sensor-only variant (when flight cycle is omitted)...")
X_train_no_cyc = train_df[FEATURE_COLS_SENSORS_ONLY]
X_val_no_cyc = val_df[FEATURE_COLS_SENSORS_ONLY]
X_test_no_cyc = test_df[FEATURE_COLS_SENSORS_ONLY]

rf_sensors_only = RandomForestClassifier(
    n_estimators=120, max_depth=12, min_samples_leaf=5, class_weight="balanced",
    random_state=RANDOM_STATE, n_jobs=-1
)
rf_sensors_only.fit(X_train_no_cyc, y_train)
calib_sensors_only = CalibratedClassifierCV(estimator=rf_sensors_only, method="sigmoid", cv="prefit")
calib_sensors_only.fit(X_val_no_cyc, y_val)

probs_no_cyc = calib_sensors_only.predict_proba(X_test_no_cyc)[:, 1]
preds_no_cyc = (probs_no_cyc >= 0.5).astype(int)
sensor_only_metrics = {
    "accuracy": round(float(accuracy_score(y_test, preds_no_cyc)), 4),
    "recall_critical": round(float(recall_score(y_test, preds_no_cyc)), 4),
    "precision": round(float(precision_score(y_test, preds_no_cyc)), 4),
    "f1": round(float(f1_score(y_test, preds_no_cyc)), 4),
    "roc_auc": round(float(roc_auc_score(y_test, probs_no_cyc)), 4),
    "brier_score": round(float(brier_score_loss(y_test, probs_no_cyc)), 4)
}
print(f"  Sensor-Only Model -> Acc: {sensor_only_metrics['accuracy']*100:.2f}%, Recall: {sensor_only_metrics['recall_critical']*100:.2f}%, ROC-AUC: {sensor_only_metrics['roc_auc']:.4f}, Brier: {sensor_only_metrics['brier_score']:.4f}")

# -------------------------------------------------------------
# 7. Generate Reliability Calibration Curves Chart
# -------------------------------------------------------------
plt.figure(figsize=(8, 6), dpi=150)
plt.plot([0, 1], [0, 1], "k--", label="Perfectly Calibrated (Ideal)", alpha=0.7)

colors = {"Random Forest": "#0ea5e9", "HistGradientBoosting": "#10b981", "Logistic Regression": "#f59e0b", "MLP (Neural Net)": "#8b5cf6"}
for name, cal_m in calibrated_models.items():
    probs = cal_m.predict_proba(X_test)[:, 1]
    prob_true, prob_pred = calibration_curve(y_test, probs, n_bins=10)
    plt.plot(prob_pred, prob_true, marker="o", label=f"{name} (Brier: {results[name]['brier_score']:.4f})", color=colors.get(name, "#000"))

plt.title("Failure Probability Calibration Curve (Comprehensive Fleet, 53 Test Engines)", fontsize=11, fontweight="bold", pad=12)
plt.xlabel("Mean Predicted Probability", fontsize=10)
plt.ylabel("Observed Fraction of Positives (Failures)", fontsize=10)
plt.grid(True, linestyle=":", alpha=0.6)
plt.legend(loc="lower right", fontsize=9)
plt.tight_layout()
calib_chart_path = "reports/failure_single_calibration_curve.png"
plt.savefig(calib_chart_path)
plt.close()
print(f"Saved calibration curve chart to {calib_chart_path}")

# -------------------------------------------------------------
# 8. SHAP Explainer Setup
# -------------------------------------------------------------
shap_available = False
try:
    import shap
    print("\nInitializing SHAP TreeExplainer...")
    shap_explainer = shap.TreeExplainer(champion_base_model)
    shap_available = True
    print("SHAP TreeExplainer initialized successfully.")
except Exception as e:
    print(f"Notice: Using Tree feature importance fallback: {e}")

feature_importances = dict(zip(FEATURE_COLS_WITH_CYCLE, [round(float(v), 4) for v in champion_base_model.feature_importances_]))
print(f"Feature Importances: {feature_importances}")

# -------------------------------------------------------------
# 9. Save Artifacts Bundle
# -------------------------------------------------------------
single_model_artifact = {
    "champion_model_name": CHAMPION_NAME,
    "model_with_cycle": champion_calibrated,
    "model_sensors_only": calib_sensors_only,
    "base_rf_with_cycle": champion_base_model,
    "feature_cols_with_cycle": FEATURE_COLS_WITH_CYCLE,
    "feature_cols_sensors_only": FEATURE_COLS_SENSORS_ONLY,
    "active_sensors": ACTIVE_SENSORS,
    "sensor_bounds": sensor_bounds,
    "sensor_definitions": SENSOR_DEFINITIONS,
    "feature_importances": feature_importances,
    "shap_available": shap_available,
    "status_thresholds": {
        "normal_max": 30.0,
        "watch_max": 60.0
    },
    "note": "Trained on comprehensive NASA C-MAPSS fleet (FD003 + FD004, 349 engines, 85,969 cycles). Calibrated with Platt scaling."
}

artifact_path = "models/failure_single_model.pkl"
joblib.dump(single_model_artifact, artifact_path)
print(f"\nArtifacts saved successfully to {artifact_path}")

metrics_payload = {
    "champion_model": CHAMPION_NAME,
    "model_type": "Calibrated Random Forest (Platt Scaled)",
    "calibration_method": "Platt Sigmoidal Scaling (cv=prefit)",
    "target": "Binary Failure within <= 30 cycles (multi-regime run-to-failure cycles)",
    "features_used": FEATURE_COLS_WITH_CYCLE,
    "active_sensor_count": len(ACTIVE_SENSORS),
    "sensors_available": list(SENSOR_DEFINITIONS.keys()),
    "sensors_missing": [],
    "comparison": results,
    "champion_metrics": results[CHAMPION_NAME],
    "sensor_only_variant_metrics": sensor_only_metrics,
    "sensor_bounds": sensor_bounds,
    "fleet_engines_trained": total_engines,
    "fleet_cycles_trained": total_cycles
}

with open("models/failure_single_metrics.json", "w") as f:
    json.dump(metrics_payload, f, indent=2)

print("Saved models/failure_single_metrics.json")
print("Comprehensive fleet retraining complete!\n")
