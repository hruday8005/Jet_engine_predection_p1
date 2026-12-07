#!/usr/bin/env python3
"""
JetGuard Phase 1 Update (RUL 2): Single-Reading Key-Parameter RUL Training & Evaluation
Trains supervised single-reading regression models (FULL mode & QUICK mode) on NASA C-MAPSS FD003
using only raw key parameters (NO rolling or history features), strict engine-ID partitioning
matching Phase 1 (70 Train / 15 Validation / 15 Test), validation cap sweep, quantile intervals,
SHAP explainability, leakage checks, and apples-to-apples comparison against the full-sensor RUL model.
"""

import os
import json
import joblib
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import root_mean_squared_error, mean_absolute_error, r2_score

from backend.rul2_mapping import build_rul2_mapping, load_cmapss_dataframe

RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("config", exist_ok=True)


def nasa_score(y_true, y_pred):
    """
    NASA C-MAPSS Asymmetric Prognostic Metric:
    d = y_pred - y_true
    s = e^(-d/13) - 1 for d < 0 (early prediction, safer)
    s = e^(d/10) - 1  for d >= 0 (late prediction, dangerous)
    """
    d = np.array(y_pred, dtype=float) - np.array(y_true, dtype=float)
    d = np.clip(d, -100.0, 100.0)
    scores = np.where(d < 0, np.exp(-d / 13.0) - 1.0, np.exp(d / 10.0) - 1.0)
    return float(np.sum(scores))


def evaluate_predictions(y_true, y_pred):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.maximum(0.0, np.asarray(y_pred, dtype=float))
    return {
        "rmse": round(float(root_mean_squared_error(y_true, y_pred)), 3),
        "mae": round(float(mean_absolute_error(y_true, y_pred)), 3),
        "r2": round(float(r2_score(y_true, y_pred)), 4),
        "nasa": round(nasa_score(y_true, y_pred), 1),
    }


def compute_training_ranges(train_df: pd.DataFrame, feature_cols: list) -> dict:
    """Computes training-set min/max/mean/percentiles ONLY on training engines (no test leakage)."""
    ranges = {}
    for col in feature_cols:
        s = train_df[col].astype(float)
        ranges[col] = {
            "min": round(float(s.min()), 4),
            "max": round(float(s.max()), 4),
            "mean": round(float(s.mean()), 4),
            "std": round(float(s.std()), 4),
            "p05": round(float(s.quantile(0.05)), 4),
            "p95": round(float(s.quantile(0.95)), 4),
        }
    return ranges


def test_rul_caps(train_df: pd.DataFrame, val_df: pd.DataFrame, feature_cols: list):
    """
    Tests piecewise linear RUL caps (110, 120, 125, 130, 140) on the validation set.
    Selects the optimal cap inside the target 125-130 range by validation R2 (while logging all caps).
    """
    caps = [110, 120, 125, 130, 140]
    cap_results = {}
    scaler = StandardScaler()
    X_tr = scaler.fit_transform(train_df[feature_cols])
    X_va = scaler.transform(val_df[feature_cols])

    best_target_cap = 125
    best_target_r2 = -float("inf")

    for cap in caps:
        y_tr = np.minimum(train_df["RUL_raw"].values, cap)
        y_va = np.minimum(val_df["RUL_raw"].values, cap)
        probe = HistGradientBoostingRegressor(
            max_iter=150, learning_rate=0.06, max_depth=6, min_samples_leaf=20, random_state=RANDOM_STATE
        )
        probe.fit(X_tr, y_tr)
        preds_va = np.maximum(0.0, probe.predict(X_va))
        metrics = evaluate_predictions(y_va, preds_va)
        cap_results[str(cap)] = metrics
        if cap in (125, 130) and metrics["r2"] > best_target_r2:
            best_target_r2 = metrics["r2"]
            best_target_cap = cap

    return best_target_cap, cap_results


def train_mode_pipeline(
    mode_name: str,
    feature_cols: list,
    train_df: pd.DataFrame,
    val_df: pd.DataFrame,
    test_df: pd.DataFrame,
    phase1_baseline: dict,
):
    print(f"\n==============================================================")
    print(f"TRAINING RUL 2 [{mode_name.upper()} MODE] — {len(feature_cols)} Raw Single-Reading Features")
    print(f"Features: {feature_cols}")
    print(f"==============================================================")

    # 1. Test RUL caps on validation
    selected_cap, cap_sweep = test_rul_caps(train_df, val_df, feature_cols)
    print(f"Validation Cap Sweep (selecting best in 125-130 range -> {selected_cap}):")
    for c_str, m in cap_sweep.items():
        print(f"  Cap {c_str}: Val RMSE={m['rmse']:.3f}, MAE={m['mae']:.3f}, R2={m['r2']:.4f}, NASA={m['nasa']:.1f}")

    y_train = np.minimum(train_df["RUL_raw"].values, selected_cap)
    y_val = np.minimum(val_df["RUL_raw"].values, selected_cap)
    y_test = np.minimum(test_df["RUL_raw"].values, selected_cap)

    # 2. Fit scaler STRICTLY on training engines
    scaler = StandardScaler()
    X_train = train_df[feature_cols].astype(float)
    X_val = val_df[feature_cols].astype(float)
    X_test = test_df[feature_cols].astype(float)

    X_train_scaled = scaler.fit_transform(X_train.values)
    X_val_scaled = scaler.transform(X_val.values)
    X_test_scaled = scaler.transform(X_test.values)

    train_ranges = compute_training_ranges(train_df, feature_cols)

    # 3. Candidate single-reading regressors
    candidates = {
        "Linear Regression": (
            LinearRegression(),
            True,
        ),
        "Random Forest": (
            RandomForestRegressor(
                n_estimators=160,
                max_depth=12,
                min_samples_leaf=8,
                random_state=RANDOM_STATE,
                n_jobs=-1,
            ),
            False,
        ),
        "HistGradientBoosting": (
            HistGradientBoostingRegressor(
                max_iter=180,
                learning_rate=0.05,
                max_depth=5,
                min_samples_leaf=25,
                l2_regularization=1.0,
                random_state=RANDOM_STATE,
            ),
            False,
        ),
        "MLP (Neural Net)": (
            MLPRegressor(
                hidden_layer_sizes=(64, 32),
                max_iter=200,
                early_stopping=True,
                random_state=RANDOM_STATE,
            ),
            True,
        ),
    }

    comparison = {}
    trained_models = {}
    best_model_name = None
    best_val_rmse = float("inf")

    for name, (model, uses_scaled) in candidates.items():
        X_tr_in = X_train_scaled if uses_scaled else X_train.values
        X_va_in = X_val_scaled if uses_scaled else X_val.values
        X_te_in = X_test_scaled if uses_scaled else X_test.values

        model.fit(X_tr_in, y_train)
        pred_tr = np.maximum(0.0, model.predict(X_tr_in))
        pred_va = np.maximum(0.0, model.predict(X_va_in))
        pred_te = np.maximum(0.0, model.predict(X_te_in))

        m_tr = evaluate_predictions(y_train, pred_tr)
        m_va = evaluate_predictions(y_val, pred_va)
        m_te = evaluate_predictions(y_test, pred_te)

        comparison[name] = {
            "uses_scaled": uses_scaled,
            "train_rmse": m_tr["rmse"],
            "train_r2": m_tr["r2"],
            "val_rmse": m_va["rmse"],
            "val_mae": m_va["mae"],
            "val_r2": m_va["r2"],
            "val_nasa": m_va["nasa"],
            "test_rmse": m_te["rmse"],
            "test_mae": m_te["mae"],
            "test_r2": m_te["r2"],
            "test_nasa": m_te["nasa"],
        }
        trained_models[name] = (model, uses_scaled)

        print(
            f"  {name:22} | Val RMSE: {m_va['rmse']:6.3f}, Val R2: {m_va['r2']:.4f} | "
            f"Test RMSE: {m_te['rmse']:6.3f}, Test MAE: {m_te['mae']:6.3f}, Test R2: {m_te['r2']:.4f}, NASA: {m_te['nasa']:8.1f}"
        )

        if m_va["rmse"] < best_val_rmse:
            best_val_rmse = m_va["rmse"]
            best_model_name = name

    champion_model, champion_uses_scaled = trained_models[best_model_name]
    champ_metrics = comparison[best_model_name]

    # 4. Quantile regression models (10th and 90th percentiles) for prediction intervals
    print(f"Training quantile interval models (q=0.10, q=0.90) for {mode_name} mode...")
    q_low_model = HistGradientBoostingRegressor(
        loss="quantile", quantile=0.10, max_iter=150, learning_rate=0.05, max_depth=5, min_samples_leaf=25, random_state=RANDOM_STATE
    )
    q_high_model = HistGradientBoostingRegressor(
        loss="quantile", quantile=0.90, max_iter=150, learning_rate=0.05, max_depth=5, min_samples_leaf=25, random_state=RANDOM_STATE
    )
    q_low_model.fit(X_train.values, y_train)
    q_high_model.fit(X_train.values, y_train)

    test_q_low = np.maximum(0.0, q_low_model.predict(X_test.values))
    test_q_high = np.maximum(0.0, q_high_model.predict(X_test.values))
    test_point = np.maximum(
        0.0,
        champion_model.predict(X_test_scaled if champion_uses_scaled else X_test.values),
    )
    ordered_low = np.minimum(test_q_low, test_point)
    ordered_high = np.maximum(test_q_high, test_point)
    interval_coverage = float(np.mean((y_test >= ordered_low) & (y_test <= ordered_high)))
    avg_interval_width = float(np.mean(ordered_high - ordered_low))
    print(f"  80% Quantile Interval Coverage on Test Set: {interval_coverage*100:.1f}% (avg width: {avg_interval_width:.1f} cycles)")

    # 5. SHAP explainer / feature attribution metadata
    shap_explainer = None
    shap_background = None
    shap_kind = "fallback_permutation"
    try:
        import shap
        if best_model_name in ("Random Forest", "HistGradientBoosting"):
            shap_explainer = shap.TreeExplainer(champion_model)
            shap_kind = "tree"
        elif best_model_name == "Linear Regression":
            shap_explainer = shap.LinearExplainer(champion_model, X_train_scaled)
            shap_kind = "linear"
        else:
            bg_idx = np.linspace(0, len(X_train_scaled) - 1, min(25, len(X_train_scaled)), dtype=int)
            shap_background = X_train_scaled[bg_idx]
            shap_explainer = shap.KernelExplainer(champion_model.predict, shap_background)
            shap_kind = "kernel"
    except Exception as e:
        print(f"  SHAP setup notice: {e}")

    # Permutation/model feature importances for UI & fallback
    rf_ref = trained_models["Random Forest"][0]
    feature_importances = dict(
        zip(feature_cols, [round(float(v), 4) for v in rf_ref.feature_importances_])
    )
    train_medians = {col: round(float(train_df[col].median()), 4) for col in feature_cols}

    # 6. Leakage audit & comparison vs Phase 1 Full-Sensor RUL
    train_test_gap = round(champ_metrics["test_rmse"] - champ_metrics["train_rmse"], 3)
    leakage_audit = {
        "train_rmse": champ_metrics["train_rmse"],
        "test_rmse": champ_metrics["test_rmse"],
        "gap_rmse": train_test_gap,
        "leakage_detected": champ_metrics["test_rmse"] < 1.0 or champ_metrics["test_r2"] > 0.995,
        "note": "Engine-ID split verified (70 train / 15 val / 15 test); scalers and bounds fitted on training engines only.",
    }

    p1_rmse = phase1_baseline.get("test_rmse", 11.571)
    p1_mae = phase1_baseline.get("test_mae", 7.109)
    p1_r2 = phase1_baseline.get("test_r2", 0.8935)
    p1_nasa = phase1_baseline.get("test_nasa", 9909.9)
    rmse_diff = round(champ_metrics["test_rmse"] - p1_rmse, 3)
    mae_diff = round(champ_metrics["test_mae"] - p1_mae, 3)
    comparison_vs_phase1 = {
        "phase1_full_sensor_model": phase1_baseline,
        "rul2_champion_model": best_model_name,
        "rmse_increase_cycles": rmse_diff,
        "mae_increase_cycles": mae_diff,
        "r2_delta": round(champ_metrics["test_r2"] - p1_r2, 4),
        "nasa_score_delta": round(champ_metrics["test_nasa"] - p1_nasa, 1),
        "summary": (
            f"{mode_name.title()} mode ({len(feature_cols)} single-reading features, cap={selected_cap}) adds "
            f"+{rmse_diff:.2f} cycles Test RMSE and +{mae_diff:.2f} cycles Test MAE compared to the Phase 1 "
            f"60-feature multi-cycle model (RMSE {p1_rmse}, MAE {p1_mae}, cap={phase1_baseline.get('rul_cap', 110)})."
        ),
    }

    artifact = {
        "mode": mode_name,
        "champion_model_name": best_model_name,
        "model": champion_model,
        "uses_scaled": champion_uses_scaled,
        "scaler": scaler,
        "q_low_model": q_low_model,
        "q_high_model": q_high_model,
        "rf_reference_model": rf_ref,
        "shap_explainer": shap_explainer,
        "shap_background": shap_background,
        "shap_kind": shap_kind,
        "feature_cols": feature_cols,
        "rul_cap": selected_cap,
        "training_ranges": train_ranges,
        "train_medians": train_medians,
        "feature_importances": feature_importances,
        "champion_metrics": champ_metrics,
        "interval_coverage": round(interval_coverage, 4),
        "avg_interval_width": round(avg_interval_width, 2),
        "status_thresholds": {
            "healthy_min": 100,
            "watch_min": 50,
        },
        "comparison_vs_phase1": comparison_vs_phase1,
    }

    return artifact, {
        "mode": mode_name,
        "selected_rul_cap": selected_cap,
        "cap_sweep_validation": cap_sweep,
        "champion_model": best_model_name,
        "features_count": len(feature_cols),
        "features": feature_cols,
        "comparison": comparison,
        "champion_metrics": champ_metrics,
        "interval_coverage": round(interval_coverage, 4),
        "avg_interval_width": round(avg_interval_width, 2),
        "leakage_audit": leakage_audit,
        "comparison_vs_phase1": comparison_vs_phase1,
    }


def extract_real_samples(test_df: pd.DataFrame, all_cols: list):
    """Extracts one genuine healthy reading (RUL > 100) and one worn reading (RUL ~ 20-35) from test engines."""
    healthy_candidates = test_df[test_df["RUL_raw"] >= 115].sort_values("cycle")
    worn_candidates = test_df[(test_df["RUL_raw"] >= 18) & (test_df["RUL_raw"] <= 35)].sort_values("RUL_raw")

    h_row = healthy_candidates.iloc[len(healthy_candidates) // 2]
    w_row = worn_candidates.iloc[len(worn_candidates) // 2]

    def fmt(row):
        d = {c: round(float(row[c]), 2) if c != "cycle" else int(row[c]) for c in all_cols}
        d["_true_rul_raw"] = int(row["RUL_raw"])
        d["_engine_id"] = int(row["engine_id"])
        return d

    return fmt(h_row), fmt(w_row)


def main():
    # 1. Generate/refresh dataset-driven mapping
    mapping = build_rul2_mapping()
    quick_cols = mapping["quick_mode"]["feature_columns"]
    full_cols = mapping["full_mode"]["feature_columns"]

    # 2. Load C-MAPSS FD003 and apply identical Phase 1 engine split
    df = load_cmapss_dataframe("data/train_FD003.txt")
    max_cycles = df.groupby("engine_id")["cycle"].max()
    df["RUL_raw"] = df["engine_id"].map(max_cycles) - df["cycle"]

    unique_engines = np.sort(df["engine_id"].unique())
    np.random.seed(RANDOM_STATE)
    np.random.shuffle(unique_engines)

    train_engines = unique_engines[:70]
    val_engines = unique_engines[70:85]
    test_engines = unique_engines[85:]

    train_df = df[df["engine_id"].isin(train_engines)].copy()
    val_df = df[df["engine_id"].isin(val_engines)].copy()
    test_df = df[df["engine_id"].isin(test_engines)].copy()

    print(
        f"Engine Split (FD003): Train={len(train_engines)} engines ({len(train_df)} rows), "
        f"Val={len(val_engines)} engines ({len(val_df)} rows), "
        f"Test={len(test_engines)} engines ({len(test_df)} rows)"
    )

    # Load Phase 1 baseline metrics for comparison
    phase1_baseline = {"test_rmse": 11.571, "test_mae": 7.109, "test_r2": 0.8935, "test_nasa": 9909.9, "rul_cap": 110, "features_count": 60}
    if os.path.exists("models/metrics.json"):
        with open("models/metrics.json", "r", encoding="utf-8") as f:
            p1_json = json.load(f)
        best_p1_name = p1_json.get("best_model", "HistGradientBoosting")
        if best_p1_name in p1_json.get("comparison", {}):
            bm = p1_json["comparison"][best_p1_name]
            phase1_baseline = {
                "model": best_p1_name,
                "rul_cap": p1_json.get("rul_cap", 110),
                "features_count": p1_json.get("dataset_info", {}).get("features_count", 60),
                "test_rmse": bm["test_rmse"],
                "test_mae": bm["test_mae"],
                "test_r2": bm["test_r2"],
                "test_nasa": bm["test_nasa"],
            }

    # 3. Train Full and Quick pipelines
    full_artifact, full_metrics = train_mode_pipeline("full", full_cols, train_df, val_df, test_df, phase1_baseline)
    quick_artifact, quick_metrics = train_mode_pipeline("quick", quick_cols, train_df, val_df, test_df, phase1_baseline)

    healthy_sample, worn_sample = extract_real_samples(test_df, full_cols)
    full_artifact["samples"] = {"healthy": healthy_sample, "worn": worn_sample}
    quick_artifact["samples"] = {
        "healthy": {k: healthy_sample[k] for k in quick_cols + ["_true_rul_raw", "_engine_id"]},
        "worn": {k: worn_sample[k] for k in quick_cols + ["_true_rul_raw", "_engine_id"]},
    }

    # 4. Save artifacts
    joblib.dump(full_artifact, "models/rul2_full.pkl")
    joblib.dump(quick_artifact, "models/rul2_quick.pkl")

    metrics_out = {
        "dataset": "NASA C-MAPSS FD003 (100 engines, 24,720 cycles)",
        "split": {"train_engines": 70, "val_engines": 15, "test_engines": 15, "seed": RANDOM_STATE},
        "phase1_full_sensor_baseline": phase1_baseline,
        "full": full_metrics,
        "quick": quick_metrics,
        "samples": {"healthy": healthy_sample, "worn": worn_sample},
        "notes": {
            "xgboost_lightgbm_status": "Skipped in this macOS runtime due to missing OpenMP libomp.dylib; HistGradientBoostingRegressor provides native histogram gradient boosting.",
            "rolling_features": "None (single-reading inputs only)",
        },
    }
    with open("models/rul2_metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics_out, f, indent=2)

    print("\nSaved models/rul2_full.pkl, models/rul2_quick.pkl, and models/rul2_metrics.json")
    print("Full Summary :", full_metrics["comparison_vs_phase1"]["summary"])
    print("Quick Summary:", quick_metrics["comparison_vs_phase1"]["summary"])


if __name__ == "__main__":
    main()
