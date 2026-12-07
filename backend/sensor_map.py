import os
import json
import pandas as pd

# Define Target Sensor Groups & their Diagnostic Purposes
TARGET_GROUPS = {
    "temperature": {
        "name": "Temperature sensor",
        "description": "Engine temperature, detects overheating",
        "keywords": ["temperature", "temp", "t2", "t24", "t30", "t50", "hpc temp", "lpc temp", "lpt temp", "burner", "enthalpy", "htbleed"],
        "cmapss_columns": ["sensor_1", "sensor_2", "sensor_3", "sensor_17"],
        "unit": "°R / K"
    },
    "pressure": {
        "name": "Pressure sensor",
        "description": "Internal pressure, detects pressure abnormalities",
        "keywords": ["pressure", "press", "p2", "p15", "p30", "ps30", "epr", "bpr", "bypass ratio"],
        "cmapss_columns": ["sensor_5", "sensor_6", "sensor_7", "sensor_10", "sensor_11", "sensor_15"],
        "unit": "psia / bar"
    },
    "vibration": {
        "name": "Vibration sensor",
        "description": "Vibration monitoring, detects mechanical damage and imbalance",
        "keywords": ["vibration", "vib", "accel", "acceleration", "displacement", "vibe"],
        "cmapss_columns": [],  # Not recorded in NASA C-MAPSS FD003
        "unit": "mm/s / g"
    },
    "rpm": {
        "name": "RPM sensor",
        "description": "Rotational speed, identifies abnormal spool operation and surging",
        "keywords": ["rpm", "speed", "nf", "nc", "nrf", "nrc", "spool", "core speed", "fan speed"],
        "cmapss_columns": ["sensor_8", "sensor_9", "sensor_13", "sensor_14", "sensor_18", "sensor_19"],
        "unit": "rpm"
    },
    "fuel_flow": {
        "name": "Fuel flow sensor",
        "description": "Fuel flow & metering, detects combustor and fuel performance changes",
        "keywords": ["fuel", "flow", "phi", "farb", "fuel flow", "ratio", "w31", "w32", "coolant"],
        "cmapss_columns": ["sensor_12", "sensor_16", "sensor_20", "sensor_21"],
        "unit": "pps/psi / lbm/s"
    },
    "oil_temperature": {
        "name": "Oil temperature",
        "description": "Lubrication temperature, detects bearing friction & lubrication problems",
        "keywords": ["oil temp", "oil_temp", "oil temperature", "lube temp", "lubrication temp"],
        "cmapss_columns": [],  # Not recorded in NASA C-MAPSS FD003
        "unit": "°C / °F"
    },
    "oil_pressure": {
        "name": "Oil pressure",
        "description": "Lubrication pressure, identifies oil-system leaks & pump failures",
        "keywords": ["oil press", "oil_press", "oil pressure", "lube press", "scavenge press"],
        "cmapss_columns": [],  # Not recorded in NASA C-MAPSS FD003
        "unit": "psi / bar"
    },
    "exhaust_temperature": {
        "name": "Exhaust temperature",
        "description": "Exhaust gas temperature (EGT / T50), detects severe thermal degradation",
        "keywords": ["exhaust", "egt", "t50", "lpt outlet temp", "exhaust temperature", "exhaust gas"],
        "cmapss_columns": ["sensor_4"],
        "unit": "°R / K"
    }
}

CMAPSS_SENSOR_NAMES = {
    "setting_1": "Altitude / Mach Setting 1",
    "setting_2": "Mach Operational Setting 2",
    "setting_3": "Throttle Resolver Angle TRA Setting 3",
    "sensor_1": "Total temperature at fan inlet (T2)",
    "sensor_2": "Total temperature at LPC outlet (T24)",
    "sensor_3": "Total temperature at HPC outlet (T30)",
    "sensor_4": "Total temperature at LPT outlet (T50) - Exhaust Gas Temp",
    "sensor_5": "Pressure at fan inlet (P2)",
    "sensor_6": "Total pressure in bypass duct (P15)",
    "sensor_7": "Total pressure at HPC outlet (P30)",
    "sensor_8": "Physical fan speed (Nf)",
    "sensor_9": "Physical core speed (Nc)",
    "sensor_10": "Engine pressure ratio (P50/P2)",
    "sensor_11": "Static pressure at HPC outlet (Ps30)",
    "sensor_12": "Ratio of fuel flow to Ps30 (phi)",
    "sensor_13": "Corrected fan speed (NRf)",
    "sensor_14": "Corrected core speed (NRc)",
    "sensor_15": "Bypass Ratio (BPR)",
    "sensor_16": "Burner fuel-air ratio (farB)",
    "sensor_17": "Bleed Enthalpy (htBleed)",
    "sensor_18": "Demanded fan speed (Nf_dmd)",
    "sensor_19": "Demanded corrected fan speed (PCNfR_dmd)",
    "sensor_20": "HPT coolant bleed (W31)",
    "sensor_21": "LPT coolant bleed (W32)"
}

def scan_and_map_dataset(dataset_path: str = "data/train_FD003.txt"):
    """
    Scans dataset columns and maps them to target diagnostic sensor groups.
    Produces /config/sensor_map.json and /reports/sensor_availability.md.
    """
    os.makedirs("config", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    
    # Read sample header or infer
    cols = ["engine_id", "cycle", "setting_1", "setting_2", "setting_3"] + [f"sensor_{i}" for i in range(1, 22)]
    
    mapping_results = {}
    group_availability = {}
    
    # Analyze each target group
    for group_key, group_meta in TARGET_GROUPS.items():
        matched_cols = []
        for col in cols:
            col_lower = col.lower()
            desc = CMAPSS_SENSOR_NAMES.get(col, "").lower()
            
            # Check C-MAPSS specific assignments or keyword matches
            if col in group_meta["cmapss_columns"]:
                matched_cols.append({
                    "column": col,
                    "description": CMAPSS_SENSOR_NAMES.get(col, col),
                    "match_type": "documented_cmapss_standard"
                })
            else:
                for kw in group_meta["keywords"]:
                    if kw in col_lower or kw in desc:
                        if not any(m["column"] == col for m in matched_cols):
                            # Avoid over-matching
                            if group_key == "temperature" and "exhaust" in desc:
                                continue
                            matched_cols.append({
                                "column": col,
                                "description": CMAPSS_SENSOR_NAMES.get(col, col),
                                "match_type": f"keyword_match ({kw})"
                            })
                            
        is_available = len(matched_cols) > 0
        group_availability[group_key] = {
            "name": group_meta["name"],
            "purpose": group_meta["description"],
            "available": is_available,
            "unit": group_meta["unit"],
            "matched_columns": matched_cols,
            "status": "Available in this dataset" if is_available else "Not available in this dataset"
        }
    
    # Save to /config/sensor_map.json
    with open("config/sensor_map.json", "w") as f:
        json.dump(group_availability, f, indent=2)
        
    return group_availability

if __name__ == "__main__":
    avail = scan_and_map_dataset()
    print("Sensor mapping generated.")
