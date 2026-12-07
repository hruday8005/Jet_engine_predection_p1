#!/usr/bin/env python3
"""
JetGuard Phase 1 Update (RUL 2): Dataset-Driven Key Parameter Mapper
Scans the active training dataset, confirms columns against NASA C-MAPSS meanings,
identifies AVAILABLE / MISSING / SUBSTITUTED parameters for Full and Quick modes,
and writes /config/rul2_map.json and /reports/rul2_feature_availability.md.
"""

import os
import json
import numpy as np
import pandas as pd

from backend.sensor_map import CMAPSS_SENSOR_NAMES

CMAPSS_COLS = ["engine_id", "cycle", "setting_1", "setting_2", "setting_3"] + [
    f"sensor_{i}" for i in range(1, 22)
]

# Target 9 Key Parameter Groups specified for RUL 2
TARGET_RUL2_GROUPS = [
    {
        "group_id": "operating_cycles",
        "label": "Engine operating cycles",
        "why_it_matters": "Tracks cumulative thermal and low-cycle mechanical fatigue accumulated over service life.",
        "unit": "cycles",
        "primary_candidates": ["cycle"],
        "supporting_candidates": [],
        "keywords": ["cycle", "cycles", "time"],
        "in_quick": True,
    },
    {
        "group_id": "egt",
        "label": "Engine temperature / EGT",
        "why_it_matters": "Measures exhaust gas thermal stress (T50) and compressor stage heating (T24, T30) as efficiency degrades.",
        "unit": "°R",
        "primary_candidates": ["sensor_4"],
        "supporting_candidates": ["sensor_3", "sensor_2"],
        "keywords": ["egt", "t50", "t30", "t24", "exhaust", "temp"],
        "in_quick": True,
    },
    {
        "group_id": "core_speed_n2",
        "label": "Core speed (N2)",
        "why_it_matters": "High-pressure core spool speed (Nc/NRc) rises or shifts to compensate for compressor/turbine losses.",
        "unit": "rpm",
        "primary_candidates": ["sensor_9"],
        "supporting_candidates": ["sensor_14"],
        "keywords": ["nc", "nrc", "core speed", "n2"],
        "in_quick": True,
    },
    {
        "group_id": "fan_speed_n1",
        "label": "Fan speed (N1)",
        "why_it_matters": "Low-pressure fan rotational speed (Nf/NRf) reflects thrust demand and fan-stage aerodynamic health.",
        "unit": "rpm",
        "primary_candidates": ["sensor_8"],
        "supporting_candidates": ["sensor_13"],
        "keywords": ["nf", "nrf", "fan speed", "n1"],
        "in_quick": True,
    },
    {
        "group_id": "pressure_ratio",
        "label": "Pressure ratio & internal pressures",
        "why_it_matters": "Captures compressor pressure rise (epr, P30, P15) and HPC static pressure (Ps30) sensitive to stall-margin erosion.",
        "unit": "ratio / psia",
        "primary_candidates": ["sensor_10"],
        "supporting_candidates": ["sensor_11", "sensor_7", "sensor_6", "sensor_5"],
        "keywords": ["epr", "pressure ratio", "ps30", "p30", "p15", "p2", "pressure"],
        "in_quick": False,
    },
    {
        "group_id": "fuel_flow",
        "label": "Fuel flow",
        "why_it_matters": "Fuel-flow-to-Ps30 ratio (phi) detects combustor efficiency shifts and extra fuel burn needed to sustain thrust.",
        "unit": "pps/psi",
        "primary_candidates": ["sensor_12"],
        "supporting_candidates": [],
        "keywords": ["phi", "fuel flow", "fuel"],
        "in_quick": False,
    },
    {
        "group_id": "vibration",
        "label": "Vibration",
        "why_it_matters": "Direct accelerometer measurement of mechanical rotor imbalance, blade rub, and bearing wear.",
        "unit": "mm/s",
        "primary_candidates": [],
        "supporting_candidates": [],
        "keywords": ["vibration", "vib", "accel", "vibe"],
        "in_quick": True,
    },
    {
        "group_id": "oil_temperature",
        "label": "Oil temperature",
        "why_it_matters": "Indicates bearing friction heat rejection and lubrication thermal breakdown.",
        "unit": "°C",
        "primary_candidates": [],
        "supporting_candidates": [],
        "keywords": ["oil temp", "oil_temp", "lube temp"],
        "in_quick": False,
    },
    {
        "group_id": "oil_pressure",
        "label": "Oil pressure",
        "why_it_matters": "Monitors lubrication pump output, filter clogging, and main-bearing oil seal integrity.",
        "unit": "psi",
        "primary_candidates": [],
        "supporting_candidates": [],
        "keywords": ["oil press", "oil_press", "lube press"],
        "in_quick": False,
    },
]

# Short display labels and unit overrides per raw column
COLUMN_METADATA = {
    "cycle": {
        "short_name": "Operating Cycles",
        "label": "Engine Operating Cycles",
        "unit": "cycles",
        "why_it_matters": "Total flight cycles run so far; captures cumulative low-cycle rotor fatigue.",
        "aliases": ["cycle", "cycles", "operating_cycles", "engine_cycles"],
    },
    "sensor_4": {
        "short_name": "EGT (T50)",
        "label": "Exhaust Gas Temp / EGT (T50)",
        "unit": "°R",
        "why_it_matters": "LPT outlet gas temperature; rises sharply under turbine thermal distress and blade erosion.",
        "aliases": ["sensor_4", "t50", "egt", "exhaust_temperature"],
    },
    "sensor_3": {
        "short_name": "HPC Temp (T30)",
        "label": "HPC Outlet Temp (T30)",
        "unit": "°R",
        "why_it_matters": "High-pressure compressor exit temperature; rises when compression efficiency drops.",
        "aliases": ["sensor_3", "t30", "hpc_temp"],
    },
    "sensor_2": {
        "short_name": "LPC Temp (T24)",
        "label": "LPC Outlet Temp (T24)",
        "unit": "°R",
        "why_it_matters": "Low-pressure compressor discharge temperature; detects booster stage heating.",
        "aliases": ["sensor_2", "t24", "lpc_temp"],
    },
    "sensor_9": {
        "short_name": "Core Speed N2 (Nc)",
        "label": "Physical Core Speed N2 (Nc)",
        "unit": "rpm",
        "why_it_matters": "High-pressure core shaft speed; governor shifts speed to offset compressor loss.",
        "aliases": ["sensor_9", "nc", "n2", "core_speed"],
    },
    "sensor_14": {
        "short_name": "Corrected N2 (NRc)",
        "label": "Corrected Core Speed (NRc)",
        "unit": "rpm",
        "why_it_matters": "Inlet-temperature-corrected core speed isolating aeromechanical wear from ambient shifts.",
        "aliases": ["sensor_14", "nrc", "corrected_core_speed"],
    },
    "sensor_8": {
        "short_name": "Fan Speed N1 (Nf)",
        "label": "Physical Fan Speed N1 (Nf)",
        "unit": "rpm",
        "why_it_matters": "Low-pressure fan rotational speed tracking thrust regime and fan blade condition.",
        "aliases": ["sensor_8", "nf", "n1", "fan_speed"],
    },
    "sensor_13": {
        "short_name": "Corrected N1 (NRf)",
        "label": "Corrected Fan Speed (NRf)",
        "unit": "rpm",
        "why_it_matters": "Inlet-normalized fan rotational speed sensitive to fan degradation.",
        "aliases": ["sensor_13", "nrf", "corrected_fan_speed"],
    },
    "sensor_10": {
        "short_name": "Pressure Ratio (epr)",
        "label": "Engine Pressure Ratio (epr / P50/P2)",
        "unit": "ratio",
        "why_it_matters": "Overall engine pressure ratio reflecting net turbine/compressor work balance.",
        "aliases": ["sensor_10", "epr", "pressure_ratio"],
    },
    "sensor_11": {
        "short_name": "HPC Static Press (Ps30)",
        "label": "HPC Static Pressure (Ps30)",
        "unit": "psia",
        "why_it_matters": "Static pressure at HPC exit; strongest C-MAPSS indicator of blade clearance wear and stall margin.",
        "aliases": ["sensor_11", "ps30", "static_pressure"],
    },
    "sensor_7": {
        "short_name": "HPC Total Press (P30)",
        "label": "HPC Outlet Total Pressure (P30)",
        "unit": "psia",
        "why_it_matters": "High-pressure compressor delivery total pressure; drops with internal flow restriction.",
        "aliases": ["sensor_7", "p30", "hpc_pressure"],
    },
    "sensor_6": {
        "short_name": "Bypass Press (P15)",
        "label": "Bypass Duct Pressure (P15)",
        "unit": "psia",
        "why_it_matters": "Fan bypass-duct total pressure tracking fan compression health.",
        "aliases": ["sensor_6", "p15", "bypass_pressure"],
    },
    "sensor_12": {
        "short_name": "Fuel Flow (phi)",
        "label": "Fuel Flow Ratio (phi to Ps30)",
        "unit": "pps/psi",
        "why_it_matters": "Fuel metering ratio; shifts as specific fuel consumption worsens.",
        "aliases": ["sensor_12", "phi", "fuel_flow"],
    },
}


def load_cmapss_dataframe(dataset_path: str = "data/train_FD003.txt") -> pd.DataFrame:
    """Loads a space-delimited C-MAPSS dataset or CSV with header inference."""
    if dataset_path.endswith(".csv"):
        df = pd.read_csv(dataset_path)
    else:
        df = pd.read_csv(dataset_path, sep=r"\s+", header=None, names=CMAPSS_COLS)
    return df


def build_rul2_mapping(
    dataset_path: str = "data/train_FD003.txt",
    rul_cap_for_stats: int = 125,
    output_json: str = "config/rul2_map.json",
    output_md: str = "reports/rul2_feature_availability.md",
) -> dict:
    """
    Inspects the dataset columns, checks variance and correlation with RUL,
    maps available/missing/substituted RUL 2 parameters, and writes JSON + Markdown reports.
    """
    os.makedirs(os.path.dirname(output_json), exist_ok=True)
    os.makedirs(os.path.dirname(output_md), exist_ok=True)

    df = load_cmapss_dataframe(dataset_path).copy()
    if "engine_id" in df.columns and "cycle" in df.columns:
        max_cyc = df.groupby("engine_id")["cycle"].transform("max")
        df["RUL_capped"] = np.minimum(max_cyc - df["cycle"], rul_cap_for_stats)
    else:
        df["RUL_capped"] = np.nan

    available_cols = set(df.columns)
    col_stats = {}
    for col in df.columns:
        if col in ("engine_id", "RUL_capped"):
            continue
        series = df[col].astype(float)
        std_val = float(series.std())
        is_constant = std_val < 1e-6
        corr_val = None
        if not is_constant and df["RUL_capped"].notna().all():
            corr_val = float(series.corr(df["RUL_capped"]))
        col_stats[col] = {
            "min": round(float(series.min()), 4),
            "max": round(float(series.max()), 4),
            "mean": round(float(series.mean()), 4),
            "std": round(std_val, 4),
            "p05": round(float(series.quantile(0.05)), 4),
            "p95": round(float(series.quantile(0.95)), 4),
            "is_constant": is_constant,
            "corr_with_rul": round(corr_val, 4) if corr_val is not None and not np.isnan(corr_val) else None,
        }

    parameter_groups = {}
    full_features = []
    missing_groups = []
    constant_skipped = []

    for group in TARGET_RUL2_GROUPS:
        gid = group["group_id"]
        matched_primary = []
        matched_supporting = []

        for col in group["primary_candidates"]:
            if col in available_cols:
                if col_stats[col]["is_constant"]:
                    constant_skipped.append({"column": col, "group": gid, "value": col_stats[col]["mean"]})
                else:
                    matched_primary.append(col)

        for col in group["supporting_candidates"]:
            if col in available_cols:
                if col_stats[col]["is_constant"]:
                    constant_skipped.append({"column": col, "group": gid, "value": col_stats[col]["mean"]})
                else:
                    matched_supporting.append(col)

        # Fallback keyword scan if not already matched via C-MAPSS explicit candidates
        if not matched_primary and not matched_supporting:
            for col in available_cols:
                if col in ("engine_id", "RUL_capped"):
                    continue
                if col_stats[col]["is_constant"]:
                    continue
                desc = CMAPSS_SENSOR_NAMES.get(col, col).lower()
                col_l = col.lower()
                if any(kw in col_l or kw in desc for kw in group["keywords"]):
                    # Avoid cross-matching generic pressure/temp keywords into oil/vibration groups
                    if gid in ("vibration", "oil_temperature", "oil_pressure"):
                        continue
                    matched_primary.append(col)

        all_matched = matched_primary + matched_supporting
        is_available = len(all_matched) > 0

        if is_available:
            for c in all_matched:
                if c not in full_features:
                    full_features.append(c)
        else:
            missing_groups.append(gid)

        parameter_groups[gid] = {
            "group_id": gid,
            "label": group["label"],
            "why_it_matters": group["why_it_matters"],
            "unit": group["unit"],
            "status": "AVAILABLE" if is_available else "MISSING",
            "available": is_available,
            "note": "Available in this dataset" if is_available else "Not available in this dataset",
            "primary_column": matched_primary[0] if matched_primary else (matched_supporting[0] if matched_supporting else None),
            "supporting_columns": matched_supporting if matched_primary else matched_supporting[1:],
            "all_columns": all_matched,
            "in_quick_target": group["in_quick"],
        }

    # Build Quick mode (5 parameters): Engine Cycles + EGT + N1 + N2 + Vibration (with auto-substitution)
    quick_target_order = ["operating_cycles", "egt", "fan_speed_n1", "core_speed_n2", "vibration"]
    quick_features = []
    quick_slots = []
    substitutions = []

    used_in_quick = set()
    for gid in quick_target_order:
        grp = parameter_groups[gid]
        if grp["available"] and grp["primary_column"] not in used_in_quick:
            col = grp["primary_column"]
            used_in_quick.add(col)
            quick_features.append(col)
            quick_slots.append({
                "slot_id": gid,
                "target_name": grp["label"],
                "mapped_column": col,
                "status": "AVAILABLE",
                "substituted": False,
                "reason": f"Direct documented match ({CMAPSS_SENSOR_NAMES.get(col, col)}).",
            })
        else:
            # Find highest-correlation non-constant available column not already in Quick mode
            candidates = [
                (col, st)
                for col, st in col_stats.items()
                if col not in used_in_quick
                and col.startswith("sensor_")
                and not st["is_constant"]
                and st["corr_with_rul"] is not None
            ]
            candidates.sort(key=lambda item: abs(item[1]["corr_with_rul"]), reverse=True)
            if candidates:
                sub_col, sub_st = candidates[0]
                used_in_quick.add(sub_col)
                quick_features.append(sub_col)
                reason = (
                    f"'{grp['label']}' is not recorded in this dataset. Automatically substituted with "
                    f"'{sub_col}' ({CMAPSS_SENSOR_NAMES.get(sub_col, sub_col)}), which has the strongest "
                    f"RUL correlation (r = {sub_st['corr_with_rul']:+.4f}) among available channels and tracks "
                    f"internal HPC blade-clearance/stall-margin deterioration."
                )
                substitutions.append({
                    "missing_group": gid,
                    "missing_label": grp["label"],
                    "substitute_column": sub_col,
                    "substitute_name": CMAPSS_SENSOR_NAMES.get(sub_col, sub_col),
                    "corr_with_rul": sub_st["corr_with_rul"],
                    "reason": reason,
                })
                quick_slots.append({
                    "slot_id": gid,
                    "target_name": grp["label"],
                    "mapped_column": sub_col,
                    "status": "SUBSTITUTED",
                    "substituted": True,
                    "reason": reason,
                })
                parameter_groups[gid]["quick_substitute"] = {
                    "column": sub_col,
                    "short_name": COLUMN_METADATA.get(sub_col, {}).get("short_name", sub_col),
                    "reason": reason,
                }

    usable_group_count = sum(1 for g in parameter_groups.values() if g["available"])
    needs_synthetic_fallback = usable_group_count < 4

    # Build UI field schemas for Full & Quick modes
    def build_field_entry(col: str, mode_role: str, substituted_for: str = None, sub_reason: str = None):
        meta = COLUMN_METADATA.get(col, {})
        st = col_stats[col]
        return {
            "key": col,
            "label": meta.get("label", CMAPSS_SENSOR_NAMES.get(col, col)),
            "short_name": meta.get("short_name", col),
            "cmapss_description": CMAPSS_SENSOR_NAMES.get(col, col),
            "unit": meta.get("unit", ""),
            "why_it_matters": meta.get("why_it_matters", ""),
            "aliases": meta.get("aliases", [col]),
            "available": True,
            "status": "SUBSTITUTED" if substituted_for else "AVAILABLE",
            "substituted_for": substituted_for,
            "substitution_reason": sub_reason,
            "mode_role": mode_role,
            "min": st["min"],
            "max": st["max"],
            "mean": st["mean"],
            "p05": st["p05"],
            "p95": st["p95"],
            "corr_with_rul": st["corr_with_rul"],
        }

    full_ui_fields = [build_field_entry(col, "full") for col in full_features]
    for gid in missing_groups:
        grp = parameter_groups[gid]
        full_ui_fields.append({
            "key": gid,
            "label": grp["label"],
            "short_name": grp["label"],
            "cmapss_description": "Not present in NASA C-MAPSS schema",
            "unit": grp["unit"],
            "why_it_matters": grp["why_it_matters"],
            "aliases": [gid],
            "available": False,
            "status": "MISSING",
            "note": "Not available in this dataset",
            "mode_role": "disabled",
        })

    quick_ui_fields = []
    for slot in quick_slots:
        sub_for = slot["target_name"] if slot["substituted"] else None
        quick_ui_fields.append(
            build_field_entry(
                slot["mapped_column"],
                "quick",
                substituted_for=sub_for,
                sub_reason=slot["reason"] if slot["substituted"] else None,
            )
        )

    mapping_payload = {
        "dataset_path": dataset_path,
        "dataset_name": "NASA C-MAPSS FD003 (100 engines, 24,720 operational cycles)",
        "total_rows": int(len(df)),
        "total_engines": int(df["engine_id"].nunique()) if "engine_id" in df.columns else 0,
        "usable_group_count": usable_group_count,
        "total_target_groups": len(TARGET_RUL2_GROUPS),
        "needs_synthetic_fallback": needs_synthetic_fallback,
        "constant_columns_excluded": constant_skipped,
        "parameter_groups": parameter_groups,
        "quick_mode": {
            "feature_columns": quick_features,
            "slots": quick_slots,
            "substitutions": substitutions,
            "fields": quick_ui_fields,
        },
        "full_mode": {
            "feature_columns": full_features,
            "missing_groups": missing_groups,
            "fields": full_ui_fields,
        },
        "notes_demo_placeholder": {
            "label": "Notes Demo Example (Placeholder Only — Non-C-MAPSS Units)",
            "description": "Illustrative example from user notes (Cycles 1250, EGT 680, N1 91, N2 84, Vibration 4.8). Real model predictions require dataset-scale thermodynamic units (°R, rpm, psia).",
            "values": {
                "cycles": 1250,
                "egt": 680,
                "n1": 91,
                "n2": 84,
                "vibration": 4.8,
            },
            "note": "Demo placeholder only; its illustrative 320-cycle note is never emitted as a real model prediction.",
        },
    }

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(mapping_payload, f, indent=2)

    # Write human-readable Markdown availability report
    lines = [
        "# RUL 2 Dataset-Driven Feature Availability & Mapping Report",
        "",
        f"**Dataset Evaluated:** `{dataset_path}` (`{mapping_payload['total_engines']}` engines, `{mapping_payload['total_rows']}` operational cycles)  ",
        f"**Usable Key Parameter Groups:** `{usable_group_count} / {len(TARGET_RUL2_GROUPS)}` (Minimum required: `4`; Synthetic fallback needed: `{'Yes' if needs_synthetic_fallback else 'No'}`)",
        "",
        "---",
        "",
        "## 1. Key Parameter Mapping Summary",
        "",
        "| # | Target Key Parameter | Status | Mapped Column(s) | Unit | Notes |",
        "|:---:|:---|:---:|:---|:---:|:---|",
    ]
    for idx, group in enumerate(TARGET_RUL2_GROUPS, 1):
        gid = group["group_id"]
        grp = parameter_groups[gid]
        if grp["available"]:
            cols_str = ", ".join(f"`{c}`" for c in grp["all_columns"])
            status = "**AVAILABLE**"
            note = f"Primary: `{grp['primary_column']}`"
        elif "quick_substitute" in grp:
            sub = grp["quick_substitute"]
            cols_str = f"*Sub:* `{sub['column']}`"
            status = "**MISSING / SUBSTITUTED**"
            note = f"Disabled in Full; Quick uses `{sub['column']}` (`r={col_stats[sub['column']]['corr_with_rul']}`)"
        else:
            cols_str = "—"
            status = "**MISSING**"
            note = "Not available in this dataset (disabled in UI, never fabricated)"
        lines.append(f"| {idx} | {grp['label']} | {status} | {cols_str} | {grp['unit']} | {note} |")

    lines += [
        "",
        "---",
        "",
        "## 2. Quick Mode (5-Parameter) Exact Column Assignment",
        "",
    ]
    for slot in quick_slots:
        c = slot["mapped_column"]
        st = col_stats[c]
        lines.append(
            f"- **{slot['target_name']}** → `{c}` ({CMAPSS_SENSOR_NAMES.get(c, c)}) — "
            f"**{slot['status']}** | Range `[{st['min']}, {st['max']}]` | Corr w/ RUL: `{st['corr_with_rul']}`  \n"
            f"  *{slot['reason']}*"
        )

    lines += [
        "",
        "---",
        "",
        "## 3. Full Mode Active Columns (`13` Features Across `6` Available Groups)",
        "",
        "| Column | Short Name | Documented C-MAPSS Meaning | Observed Min – Max | Corr w/ RUL (cap=125) |",
        "|:---|:---|:---|---:|---:|",
    ]
    for c in full_features:
        st = col_stats[c]
        meta = COLUMN_METADATA.get(c, {})
        lines.append(
            f"| `{c}` | {meta.get('short_name', c)} | {CMAPSS_SENSOR_NAMES.get(c, c)} | "
            f"`{st['min']} – {st['max']}` | `{st['corr_with_rul']}` |"
        )

    if constant_skipped:
        lines += [
            "",
            "### Constant / Zero-Variance Columns Excluded",
        ]
        for item in constant_skipped:
            lines.append(
                f"- `{item['column']}` ({CMAPSS_SENSOR_NAMES.get(item['column'], item['column'])}) — constant at `{item['value']}` (`std = 0.0` in FD003)."
            )

    lines += [
        "",
        "### Missing Parameters (Never Fabricated)",
        "- **Vibration:** Not recorded in NASA C-MAPSS FD003/FD004.",
        "- **Oil temperature:** Not recorded in NASA C-MAPSS FD003/FD004.",
        "- **Oil pressure:** Not recorded in NASA C-MAPSS FD003/FD004.",
        "",
    ]

    with open(output_md, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    return mapping_payload


if __name__ == "__main__":
    payload = build_rul2_mapping()
    print(f"Wrote config/rul2_map.json ({payload['usable_group_count']}/{payload['total_target_groups']} groups available)")
    print(f"Quick mode features ({len(payload['quick_mode']['feature_columns'])}): {payload['quick_mode']['feature_columns']}")
    print(f"Full mode features ({len(payload['full_mode']['feature_columns'])}): {payload['full_mode']['feature_columns']}")
    print("Wrote reports/rul2_feature_availability.md")
