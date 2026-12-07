# JetGuard — Jet Engine Predictive Maintenance (Phase 1)

JetGuard is an industrial-grade predictive maintenance platform designed to forecast the **Remaining Useful Life (RUL)** of high-bypass turbofan jet engines using supervised machine learning trained on multi-sensor degradation dynamics.

---

## 🚀 Key Features (Phase 1)

- **Real-Time Prognostics:** Forecasts remaining operational cycles from thermodynamic sensor streams.
- **Piecewise Linear RUL Target:** Models physical fatigue initiation by capping early-life healthy plateau cycles at 125 cycles.
- **Temporal Feature Calibration:** Captures wear velocity with per-engine 5-cycle rolling mean and standard deviation windows.
- **Zero Cross-Engine Leakage:** Validated with strict engine-level partitioning (70 engines Train / 15 Validation / 15 Test).
- **FastAPI Backend:** Asynchronous endpoints for single-reading telemetry, historical trajectories, and fleet CSV batch evaluation.
- **Modern Aerospace UI:** Dark navy/teal aesthetic, animated rotor HUD, dynamic RUL circular gauge, sensor trend forecasts, and model benchmark comparisons.

---

## 📊 Real Verified Model Benchmarks

Trained on the **NASA C-MAPSS FD003 Turbofan Engine Run-to-Failure dataset** (24,720 operational cycles across 100 aircraft units):

| Model Algorithm | Test RMSE (Cycles) | Test MAE (Cycles) | Test R² Score | Validation RMSE | Status |
|:---|:---:|:---:|:---:|:---:|:---:|
| **Random Forest Regressor** | **15.964** | **10.639** | **0.8499** | 17.514 | 🏆 **Production Best** |
| **Gradient Boosting Regressor** | 16.280 | 10.851 | 0.8439 | 17.652 | Benchmark |
| **HistGradientBoosting** | 16.369 | 10.878 | 0.8422 | 17.728 | Benchmark |
| **Linear Regression** | 17.956 | 13.285 | 0.8102 | 19.349 | Baseline |

---

## 📁 Project Directory Structure

```text
supervise_p22/
├── data/
│   ├── train_FD003.txt              # NASA C-MAPSS primary training dataset (100 engines)
│   ├── test_FD003.txt               # NASA C-MAPSS test trajectory file
│   ├── train_FD004.txt              # NASA C-MAPSS multi-condition dataset (249 engines)
│   └── synthetic_engine_data.csv    # 120-engine synthetic dataset (29,111 cycles)
├── models/
│   ├── best_model.joblib            # Serialized Random Forest model
│   ├── scaler.joblib                # Fitted feature scaler
│   ├── model_config.json            # Feature list and hyperparameters
│   ├── metrics.json                 # Real training and test benchmark metrics
│   └── sample_engines.json          # Demo engine telemetry sets for dashboard
├── reports/
│   ├── data_report.md               # Dataset analysis & sufficiency audit
│   ├── model_comparison.md          # Comprehensive training evaluation report
│   ├── model_comparison.png         # Benchmark bar chart
│   ├── predicted_vs_actual.png      # Scatter plot on unseen test engines
│   ├── error_distribution.png       # Residual error histogram
│   └── feature_importance.png       # Top 15 degradation sensor rankings
├── backend/
│   ├── main.py                      # FastAPI REST application
│   └── train_models.py              # ML training & evaluation script
├── frontend/                        # React + Tailwind + Vite application
│   ├── src/
│   │   ├── App.jsx                  # Main aerospace dashboard
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   └── vite.config.js
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment template
├── .env                             # Active environment configuration
└── README.md                        # Documentation
```

---

## 🛠️ Setup & Running Instructions

### 1. Prerequisites
- Python 3.9+
- Node.js 18+ and npm

### 2. Backend Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# (Optional) Re-run ML model training:
python backend/train_models.py

# Launch the FastAPI backend server:
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```
The API documentation is accessible at `http://localhost:8000/docs`.

### 3. Frontend Setup
```bash
cd frontend

# Install Node dependencies (if not already installed)
npm install

# Start the Vite development server
npm run dev
```
Open your browser at `http://localhost:3000`.

---

## 🔌 API Endpoints Summary

- `POST /predict`: Ingests sensor reading(s) and outputs predicted RUL, health status (`Healthy`, `Watch`, `Critical`), and sensor trajectory.
- `POST /predict-file`: Ingests a fleet CSV/TXT log and outputs batch predictions and airworthiness triage per engine.
- `GET /metrics`: Returns real model comparison metrics and dataset statistics.
- `GET /sample-data`: Returns pre-loaded demo engines for instant testing in the UI.
- `GET /reports/charts/{chart_name}`: Serves evaluation charts (`predicted_vs_actual.png`, `feature_importance.png`, etc.).

---

## 🛡️ Airworthiness Triage Thresholds

- **Healthy ($\ge$ 80 Cycles):** Normal operation. Telemetry within safe operating parameters.
- **Watch (30 – 79 Cycles):** Moderate degradation detected. Schedule borescope inspection within 25 cycles.
- **Critical (< 30 Cycles):** Severe fatigue detected. Immediate engine pull and maintenance overhaul required.
