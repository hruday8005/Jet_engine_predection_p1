# RUL 2 Dataset-Driven Feature Availability & Mapping Report

**Dataset Evaluated:** `data/train_FD003.txt` (`100` engines, `24720` operational cycles)  
**Usable Key Parameter Groups:** `6 / 9` (Minimum required: `4`; Synthetic fallback needed: `No`)

---

## 1. Key Parameter Mapping Summary

| # | Target Key Parameter | Status | Mapped Column(s) | Unit | Notes |
|:---:|:---|:---:|:---|:---:|:---|
| 1 | Engine operating cycles | **AVAILABLE** | `cycle` | cycles | Primary: `cycle` |
| 2 | Engine temperature / EGT | **AVAILABLE** | `sensor_4`, `sensor_3`, `sensor_2` | °R | Primary: `sensor_4` |
| 3 | Core speed (N2) | **AVAILABLE** | `sensor_9`, `sensor_14` | rpm | Primary: `sensor_9` |
| 4 | Fan speed (N1) | **AVAILABLE** | `sensor_8`, `sensor_13` | rpm | Primary: `sensor_8` |
| 5 | Pressure ratio & internal pressures | **AVAILABLE** | `sensor_10`, `sensor_11`, `sensor_7`, `sensor_6` | ratio / psia | Primary: `sensor_10` |
| 6 | Fuel flow | **AVAILABLE** | `sensor_12` | pps/psi | Primary: `sensor_12` |
| 7 | Vibration | **MISSING / SUBSTITUTED** | *Sub:* `sensor_11` | mm/s | Disabled in Full; Quick uses `sensor_11` (`r=-0.8045`) |
| 8 | Oil temperature | **MISSING** | — | °C | Not available in this dataset (disabled in UI, never fabricated) |
| 9 | Oil pressure | **MISSING** | — | psi | Not available in this dataset (disabled in UI, never fabricated) |

---

## 2. Quick Mode (5-Parameter) Exact Column Assignment

- **Engine operating cycles** → `cycle` (cycle) — **AVAILABLE** | Range `[1.0, 525.0]` | Corr w/ RUL: `-0.5298`  
  *Direct documented match (cycle).*
- **Engine temperature / EGT** → `sensor_4` (Total temperature at LPT outlet (T50) - Exhaust Gas Temp) — **AVAILABLE** | Range `[1377.06, 1441.16]` | Corr w/ RUL: `-0.7701`  
  *Direct documented match (Total temperature at LPT outlet (T50) - Exhaust Gas Temp).*
- **Fan speed (N1)** → `sensor_8` (Physical fan speed (Nf)) — **AVAILABLE** | Range `[2386.9, 2388.6]` | Corr w/ RUL: `-0.6341`  
  *Direct documented match (Physical fan speed (Nf)).*
- **Core speed (N2)** → `sensor_9` (Physical core speed (Nc)) — **AVAILABLE** | Range `[9017.98, 9234.35]` | Corr w/ RUL: `-0.6438`  
  *Direct documented match (Physical core speed (Nc)).*
- **Vibration** → `sensor_11` (Static pressure at HPC outlet (Ps30)) — **SUBSTITUTED** | Range `[46.69, 48.44]` | Corr w/ RUL: `-0.8045`  
  *'Vibration' is not recorded in this dataset. Automatically substituted with 'sensor_11' (Static pressure at HPC outlet (Ps30)), which has the strongest RUL correlation (r = -0.8045) among available channels and tracks internal HPC blade-clearance/stall-margin deterioration.*

---

## 3. Full Mode Active Columns (`13` Features Across `6` Available Groups)

| Column | Short Name | Documented C-MAPSS Meaning | Observed Min – Max | Corr w/ RUL (cap=125) |
|:---|:---|:---|---:|---:|
| `cycle` | Operating Cycles | cycle | `1.0 – 525.0` | `-0.5298` |
| `sensor_4` | EGT (T50) | Total temperature at LPT outlet (T50) - Exhaust Gas Temp | `1377.06 – 1441.16` | `-0.7701` |
| `sensor_3` | HPC Temp (T30) | Total temperature at HPC outlet (T30) | `1564.3 – 1615.39` | `-0.6964` |
| `sensor_2` | LPC Temp (T24) | Total temperature at LPC outlet (T24) | `640.84 – 645.11` | `-0.6817` |
| `sensor_9` | Core Speed N2 (Nc) | Physical core speed (Nc) | `9017.98 – 9234.35` | `-0.6438` |
| `sensor_14` | Corrected N2 (NRc) | Corrected core speed (NRc) | `8099.68 – 8290.55` | `-0.5636` |
| `sensor_8` | Fan Speed N1 (Nf) | Physical fan speed (Nf) | `2386.9 – 2388.6` | `-0.6341` |
| `sensor_13` | Corrected N1 (NRf) | Corrected fan speed (NRf) | `2386.93 – 2388.61` | `-0.6346` |
| `sensor_10` | Pressure Ratio (epr) | Engine pressure ratio (P50/P2) | `1.29 – 1.32` | `-0.4948` |
| `sensor_11` | HPC Static Press (Ps30) | Static pressure at HPC outlet (Ps30) | `46.69 – 48.44` | `-0.8045` |
| `sensor_7` | HPC Total Press (P30) | Total pressure at HPC outlet (P30) | `549.61 – 570.49` | `-0.3567` |
| `sensor_6` | Bypass Press (P15) | Total pressure in bypass duct (P15) | `21.45 – 21.61` | `-0.0964` |
| `sensor_12` | Fuel Flow (phi) | Ratio of fuel flow to Ps30 (phi) | `517.77 – 537.4` | `-0.375` |

### Constant / Zero-Variance Columns Excluded
- `sensor_5` (Pressure at fan inlet (P2)) — constant at `14.62` (`std = 0.0` in FD003).

### Missing Parameters (Never Fabricated)
- **Vibration:** Not recorded in NASA C-MAPSS FD003/FD004.
- **Oil temperature:** Not recorded in NASA C-MAPSS FD003/FD004.
- **Oil pressure:** Not recorded in NASA C-MAPSS FD003/FD004.
