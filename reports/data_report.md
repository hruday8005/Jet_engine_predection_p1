# JetGuard Data Analysis Report: Phase 1 (Turbofan Engine RUL)

**Date:** 2026-11-28  
**System:** JetGuard Engine Predictive Maintenance Platform  
**Target:** Remaining Useful Life (RUL) Prediction  

---

## 1. Dataset Overview

* **Primary Dataset Evaluated:** `data/train_FD003.txt` (NASA Commercial Modular Aero-Propulsion System Simulation - C-MAPSS)
* **Secondary / Extended Dataset:** `data/train_FD004.txt` (61,249 rows, 249 engines)
* **Synthetic Fallback Dataset:** `data/synthetic_engine_data.csv` (120 engines, 29,111 cycles)
* **Total Observations:** 24,720 operational cycles
* **Unique Jet Engines:** 100 units (Engines 1 through 100)
* **Columns:** 26 (Engine ID, Cycle Number, 3 Operational Settings, 21 Sensor Channels)
* **Data Types:** All continuous numeric (`float64` and `int64`)
* **Missing Values:** 0 (0.00%)
* **Duplicates:** 0 duplicate rows

---

## 2. Architecture & Column Mapping

| Category | Columns | Description |
|:---|:---|:---|
| **Identifiers** | `engine_id`, `cycle` | Engine unit number (1–100) and operational cycle time |
| **Operating Settings** | `setting_1`, `setting_2`, `setting_3` | Altitude, Mach speed, Resolver angle |
| **Sensors** | `sensor_1` to `sensor_21` | Gas temperature (T2, T24, T30, T50), pressures (P2, P15, P30, Ps30), fan/core spool speeds (Nf, Nc, NRf, NRc), fuel ratio, coolant bleed |

---

## 3. RUL Target Computation & Strategy

* **Initial State:** Ground-truth RUL was not present as an explicit column in the raw log file.
* **Calculation:** Computed per engine trajectory as:
  $$\text{RUL}_{i,t} = \max(\text{cycle}_i) - \text{cycle}_{i,t}$$
* **Piecewise Linear RUL Target (Capping at 125 cycles):**
  In early cycles, jet engine degradation is practically undetectable and sensors show baseline noise. True mechanical fatigue begins manifesting significantly after initial break-in. We cap the target at $\min(\text{RUL}, 125)$ cycles to prevent models from penalizing healthy engines operating in their plateau phase.

---

## 4. Sensor Variance & Feature Filtering

The following 7 channels exhibit near-zero variance ($\sigma < 0.001$) due to constant sea-level operating regimes and fixed actuator demands:
* `setting_2`, `setting_3`
* `sensor_1` (Total inlet temperature T2)
* `sensor_5` (Inlet pressure P2)
* `sensor_16` (Burner fuel-air ratio farB)
* `sensor_18` (Demanded fan speed Nf_dmd)
* `sensor_19` (Demanded corrected fan speed PCNfR_dmd)

**Action:** Dropped during preprocessing to prevent collinearity, zero-variance instability, and overfitting.

### Top Sensors Correlated with Degradation (Negative correlation with RUL):
1. `sensor_11` (Static pressure at HPC outlet Ps30): **-0.689**
2. `sensor_4` (Total temperature at LPT outlet T50): **-0.657**
3. `sensor_13` (Corrected fan speed NRf): **-0.656**
4. `sensor_8` (Physical fan speed Nf): **-0.655**
5. `sensor_17` (Bleed enthalpy htBleed): **-0.649**

---

## 5. Fleet Life Length & Class Distribution

* **Minimum Engine Life:** 145 cycles
* **Maximum Engine Life:** 525 cycles
* **Average Engine Life:** 247.2 cycles (Median: 220.5 cycles)
* **Lifecycle Distribution:**
  * **Critical ($\le$ 50 cycles):** 20.6%
  * **Warning (51 – 125 cycles):** 30.3%
  * **Normal (126 – 200 cycles):** 26.8%
  * **Healthy (> 200 cycles):** 22.3%

---

## 6. Data Sufficiency Decision

### **DECISION: SUFFICIENT ✅**

**Justification based on project criteria:**
1. **Engine Count & Volume:** 100 complete engine trajectories and 24,720 rows (satisfies the $\ge 100$ engines / $\ge 20,000$ rows threshold).
2. **Trajectory Completeness:** Every trajectory is a verified full run-to-failure run (from cycle 1 to catastrophic wear threshold).
3. **Sensor Quality:** 14 active, highly dynamic physical sensors exhibiting strong monotonic wear trends.
4. **Cleanliness:** 0 missing values, complete time continuity per unit.

*Note:* A realistic synthetic dataset of 120 engines (29,111 cycles) has also been generated and stored at `data/synthetic_engine_data.csv` for hybrid testing, synthetic stress-testing, and UI demonstration.
