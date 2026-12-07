import React, { useState, useEffect } from 'react';
import { 
  Activity, 
  Cpu, 
  Database, 
  AlertTriangle, 
  CheckCircle2, 
  AlertCircle, 
  Gauge, 
  TrendingDown, 
  Upload, 
  FileText, 
  Info, 
  Layers, 
  ShieldCheck, 
  BarChart3, 
  RefreshCw, 
  Zap, 
  ChevronRight, 
  ArrowUpRight,
  Flame,
  Wind,
  Sun,
  Moon,
  Sparkles,
  Radio,
  Sliders,
  Compass,
  CheckCircle,
  XCircle,
  Clock
} from 'lucide-react';
import { 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer, 
  AreaChart, 
  Area
} from 'recharts';
import Turbofan3D from './components/Turbofan3D';

const API_BASE = 'http://localhost:8000';

// Preset Profiles for Simulation & Demonstration
const DEMO_PRESETS = {
  healthy: {
    name: 'Engine #12 - Early Life (Healthy Cruise)',
    cycle: 35,
    setting_1: 0.0008,
    sensor_2: 642.15,
    sensor_3: 1584.50,
    sensor_4: 1398.20,
    sensor_6: 21.61,
    sensor_7: 554.40,
    sensor_8: 2387.98,
    sensor_9: 9052.10,
    sensor_10: 1.30,
    sensor_11: 47.15,
    sensor_12: 522.30,
    sensor_13: 2388.02,
    sensor_14: 8140.20,
    sensor_15: 8.41,
    sensor_17: 391.0,
    sensor_20: 38.92,
    sensor_21: 23.39
  },
  watch: {
    name: 'Engine #45 - Mid Life (Degradation Watch)',
    cycle: 250,
    setting_1: 0.0020,
    sensor_2: 643.95,
    sensor_3: 1604.50,
    sensor_4: 1435.50,
    sensor_6: 21.59,
    sensor_7: 550.00,
    sensor_8: 2388.15,
    sensor_9: 9100.00,
    sensor_10: 1.30,
    sensor_11: 48.15,
    sensor_12: 518.60,
    sensor_13: 2388.18,
    sensor_14: 8180.50,
    sensor_15: 8.50,
    sensor_17: 396.0,
    sensor_20: 38.35,
    sensor_21: 23.18
  },
  critical: {
    name: 'Engine #88 - Late Life (Critical Failure Imminent)',
    cycle: 275,
    setting_1: 0.0035,
    sensor_2: 644.80,
    sensor_3: 1612.00,
    sensor_4: 1448.50,
    sensor_6: 21.55,
    sensor_7: 548.20,
    sensor_8: 2388.25,
    sensor_9: 9115.00,
    sensor_10: 1.30,
    sensor_11: 48.35,
    sensor_12: 517.50,
    sensor_13: 2388.30,
    sensor_14: 8195.00,
    sensor_15: 8.60,
    sensor_17: 400.0,
    sensor_20: 37.80,
    sensor_21: 23.00
  }
};

// 8 Active Sensor Inputs Specification for Manual-Entry Mode (Comprehensive Multi-Regime Fleet)
const SENSOR_SPECS = [
  {
    key: 'sensor_2',
    label: 'LPC Outlet Temp (T24)',
    sublabel: 'Low-Pressure Compressor Discharge',
    hint: 'detects compressor thermal elevation & throttling',
    unit: '°R',
    available: true,
    placeholder: '642.46',
    min: 500.0,
    max: 660.0,
    healthyTypical: 642.28,
    criticalTypical: 643.22
  },
  {
    key: 'sensor_3',
    label: 'HPC Outlet Temp (T30)',
    sublabel: 'High-Pressure Compressor Discharge',
    hint: 'detects combustor inlet heat & core thermal load',
    unit: '°R',
    available: true,
    placeholder: '1588.08',
    min: 1200.0,
    max: 1650.0,
    healthyTypical: 1585.69,
    criticalTypical: 1598.35
  },
  {
    key: 'sensor_4',
    label: 'Exhaust Gas Temp (T50 / EGT)',
    sublabel: 'Low-Pressure Turbine Discharge (EGT)',
    hint: 'detects severe turbine thermal degradation & distress',
    unit: '°R',
    available: true,
    placeholder: '1404.47',
    min: 980.0,
    max: 1480.0,
    healthyTypical: 1400.65,
    criticalTypical: 1420.94
  },
  {
    key: 'sensor_7',
    label: 'HPC Total Pressure (P30)',
    sublabel: 'High-Pressure Compressor Discharge Total',
    hint: 'detects stage compression ratio abnormalities',
    unit: 'psia',
    available: true,
    placeholder: '555.14',
    min: 100.0,
    max: 600.0,
    healthyTypical: 554.52,
    criticalTypical: 557.85
  },
  {
    key: 'sensor_11',
    label: 'HPC Static Pressure (Ps30)',
    sublabel: 'Compressor Discharge Static Pressure',
    hint: 'detects aerodynamic stall margin loss & flow separation',
    unit: 'psia',
    available: true,
    placeholder: '47.42',
    min: 34.0,
    max: 50.0,
    healthyTypical: 47.29,
    criticalTypical: 47.94
  },
  {
    key: 'sensor_9',
    label: 'Core Spool Speed (Nc)',
    sublabel: 'High-Pressure Core Physical Spool Speed',
    hint: 'identifies rotational drag, spool speed drift & surge',
    unit: 'rpm',
    available: true,
    placeholder: '9064.11',
    min: 7800.0,
    max: 9400.0,
    healthyTypical: 9057.55,
    criticalTypical: 9092.98
  },
  {
    key: 'sensor_12',
    label: 'Fuel Flow Ratio (phi)',
    sublabel: 'Fuel Flow Ratio to Ps30 Static Pressure',
    hint: 'detects specific fuel consumption & efficiency loss',
    unit: 'pps/psi',
    available: true,
    placeholder: '523.05',
    min: 100.0,
    max: 560.0,
    healthyTypical: 522.43,
    criticalTypical: 525.75
  },
  {
    key: 'sensor_17',
    label: 'Bleed Enthalpy (htBleed)',
    sublabel: 'Customer Bleed Air Heat Enthalpy',
    hint: 'detects turbine cooling air loss & pneumatic leakage',
    unit: 'BTU/lbm',
    available: true,
    placeholder: '392.57',
    min: 290.0,
    max: 410.0,
    healthyTypical: 391.92,
    criticalTypical: 395.32
  }
];

function CircularGauge({ percent = 0, color = 'green', theme = 'dark' }) {
  const radius = 64;
  const stroke = 10;
  const normRadius = radius - stroke * 2;
  const circ = normRadius * 2 * Math.PI;
  const clamped = Math.max(0, Math.min(100, percent));
  const offset = circ - (clamped / 100) * circ;

  const strokeColor =
    color === 'red' || clamped > 60
      ? '#ef4444'
      : color === 'amber' || clamped > 30
      ? '#f59e0b'
      : '#10b981';

  return (
    <div className="relative flex items-center justify-center">
      <svg height={radius * 2} width={radius * 2} className="transform -rotate-90">
        <circle
          stroke={theme === 'dark' ? '#1e293b' : '#e2e8f0'}
          fill="transparent"
          strokeWidth={stroke}
          r={normRadius}
          cx={radius}
          cy={radius}
        />
        <circle
          stroke={strokeColor}
          fill="transparent"
          strokeWidth={stroke}
          strokeDasharray={`${circ} ${circ}`}
          style={{ strokeDashoffset: offset, transition: 'stroke-dashoffset 0.8s ease-in-out' }}
          strokeLinecap="round"
          r={normRadius}
          cx={radius}
          cy={radius}
        />
      </svg>
      <div className="absolute flex flex-col items-center justify-center text-center">
        <span
          className={`text-3xl font-extrabold font-mono tracking-tight ${
            theme === 'dark' ? 'text-white' : 'text-slate-900'
          }`}
        >
          {clamped.toFixed(1)}%
        </span>
        <span className="text-[8px] uppercase font-mono tracking-widest text-slate-400">
          PROBABILITY
        </span>
      </div>
    </div>
  );
}

export default function App() {
  // Navigation & Theme
  const [activeTab, setActiveTab] = useState('dashboard');
  const [theme, setTheme] = useState(() => {
    const saved = localStorage.getItem('jetguard_theme');
    if (saved) return saved;
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'dark';
  });

  // Backend Data
  const [apiOnline, setApiOnline] = useState(false);
  const [metrics, setMetrics] = useState(null);
  const [failureMetrics, setFailureMetrics] = useState(null);
  const [sensorMap, setSensorMap] = useState({});

  // Active Simulation State
  const [currentProfile, setCurrentProfile] = useState('watch');
  const [sensorValues, setSensorValues] = useState(DEMO_PRESETS.watch);
  
  // Phase 1 (RUL) Prediction State
  const [rulResult, setRulResult] = useState(null);
  const [rulLoading, setRulLoading] = useState(false);

  // Phase 1 Update: RUL 2 (Manual-Entry Key Parameters) State
  const [rulSubTab, setRulSubTab] = useState('rul2'); // 'rul2' | 'rul1'
  const [rul2Mode, setRul2Mode] = useState('quick'); // 'quick' | 'full'
  const [rul2Map, setRul2Map] = useState(null);
  const [rul2Metrics, setRul2Metrics] = useState(null);
  const [rul2Inputs, setRul2Inputs] = useState({
    cycle: '58',
    sensor_4: '1412.99',
    sensor_8: '2388.14',
    sensor_9: '9060.92',
    sensor_11: '47.57',
    sensor_3: '1588.86',
    sensor_2: '643.08',
    sensor_14: '8139.29',
    sensor_13: '2388.12',
    sensor_10: '1.30',
    sensor_7: '552.37',
    sensor_6: '21.61',
    sensor_12: '520.96',
  });
  const [rul2Result, setRul2Result] = useState(null);
  const [rul2Loading, setRul2Loading] = useState(false);
  const [rul2Error, setRul2Error] = useState(null);
  const [rul2IsPlaceholder, setRul2IsPlaceholder] = useState(false);

  // Phase 2 (Failure) Prediction State
  const [failureResult, setFailureResult] = useState(null);
  const [failureLoading, setFailureLoading] = useState(false);
  const [failureError, setFailureError] = useState(null);

  // Manual-Entry Failure Prediction State (8 Active Sensors)
  const [manualInputs, setManualInputs] = useState({
    sensor_2: '642.46',
    sensor_3: '1588.08',
    sensor_4: '1404.47',
    sensor_7: '555.14',
    sensor_11: '47.42',
    sensor_9: '9064.11',
    sensor_12: '523.05',
    sensor_17: '392.57',
    cycle: '120'
  });
  const [manualResult, setManualResult] = useState(null);
  const [manualLoading, setManualLoading] = useState(false);
  const [manualError, setManualError] = useState(null);
  const [singleMetrics, setSingleMetrics] = useState(null);
  const [failureTabMode, setFailureTabMode] = useState('manual'); // 'manual' | 'batch_history'

  // Batch CSV Upload State
  const [uploadFile, setUploadFile] = useState(null);
  const [uploadResult, setUploadResult] = useState(null);
  const [uploadLoading, setUploadLoading] = useState(false);

  // Theme synchronization with document element
  useEffect(() => {
    const root = document.documentElement;
    if (theme === 'dark') {
      root.classList.add('dark');
      root.classList.remove('light');
    } else {
      root.classList.add('light');
      root.classList.remove('dark');
    }
    localStorage.setItem('jetguard_theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prev => (prev === 'dark' ? 'light' : 'dark'));
  };

  // Heartbeat & Initial Artifacts
  useEffect(() => {
    const checkApi = async () => {
      try {
        const res = await fetch(`${API_BASE}/`);
        if (res.ok) setApiOnline(true);
      } catch (e) {
        setApiOnline(false);
      }
    };
    checkApi();
    const interval = setInterval(checkApi, 10000);
    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    const fetchCoreData = async () => {
      try {
        const [mRes, fRes, sRes, smRes, r2MapRes, r2MetRes] = await Promise.all([
          fetch(`${API_BASE}/metrics`),
          fetch(`${API_BASE}/failure-metrics`),
          fetch(`${API_BASE}/sensors/available`),
          fetch(`${API_BASE}/failure-single-metrics`),
          fetch(`${API_BASE}/rul2/available-parameters`),
          fetch(`${API_BASE}/rul2-metrics`)
        ]);
        if (mRes.ok) setMetrics(await mRes.json());
        if (fRes.ok) setFailureMetrics(await fRes.json());
        if (sRes.ok) setSensorMap(await sRes.json());
        if (smRes.ok) setSingleMetrics(await smRes.json());
        if (r2MapRes.ok) {
          const mapData = await r2MapRes.json();
          setRul2Map(mapData);
          if (mapData?.samples?.healthy) {
            const initVals = {};
            Object.entries(mapData.samples.healthy).forEach(([k, v]) => {
              if (!k.startsWith('_')) initVals[k] = String(v);
            });
            setRul2Inputs(prev => ({ ...prev, ...initVals }));
          }
        }
        if (r2MetRes.ok) setRul2Metrics(await r2MetRes.json());
      } catch (e) {
        console.error('Error loading API artifacts', e);
      }
    };
    fetchCoreData();
  }, []);

  // Manual-Entry Prediction Execution
  const executeManualInference = async (inputs = manualInputs) => {
    setManualLoading(true);
    setManualError(null);

    // Validation: Ensure all 8 sensor fields are non-empty valid numbers
    for (const spec of SENSOR_SPECS) {
      const val = inputs[spec.key];
      if (val === '' || val === null || isNaN(Number(val))) {
        setManualError(`Please enter a valid numeric value for ${spec.label} (${spec.sublabel}).`);
        setManualLoading(false);
        return;
      }
    }

    try {
      const payload = {
        sensor_2: parseFloat(inputs.sensor_2),
        sensor_3: parseFloat(inputs.sensor_3),
        sensor_4: parseFloat(inputs.sensor_4),
        sensor_7: parseFloat(inputs.sensor_7),
        sensor_11: parseFloat(inputs.sensor_11),
        sensor_9: parseFloat(inputs.sensor_9),
        sensor_12: parseFloat(inputs.sensor_12),
        sensor_17: parseFloat(inputs.sensor_17),
        cycle: (inputs.cycle && !isNaN(Number(inputs.cycle))) ? parseFloat(inputs.cycle) : null
      };

      const res = await fetch(`${API_BASE}/predict-failure-manual`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || 'Manual prediction request failed.');
      }

      const data = await res.json();
      setManualResult(data);
    } catch (err) {
      setManualError(err.message);
    } finally {
      setManualLoading(false);
    }
  };

  const fillHealthySample = () => {
    const healthy = {
      sensor_2: '642.28',
      sensor_3: '1585.69',
      sensor_4: '1400.65',
      sensor_7: '554.52',
      sensor_11: '47.29',
      sensor_9: '9057.55',
      sensor_12: '522.43',
      sensor_17: '391.92',
      cycle: '35'
    };
    setManualInputs(healthy);
    setManualError(null);
    executeManualInference(healthy);
  };

  const fillFaultySample = () => {
    const faulty = {
      sensor_2: '644.80',
      sensor_3: '1612.00',
      sensor_4: '1448.50',
      sensor_7: '548.20',
      sensor_11: '48.35',
      sensor_9: '9115.00',
      sensor_12: '517.50',
      sensor_17: '398.00',
      cycle: '275'
    };
    setManualInputs(faulty);
    setManualError(null);
    executeManualInference(faulty);
  };

  const clearManualForm = () => {
    setManualInputs({
      sensor_2: '',
      sensor_3: '',
      sensor_4: '',
      sensor_7: '',
      sensor_11: '',
      sensor_9: '',
      sensor_12: '',
      sensor_17: '',
      cycle: ''
    });
    setManualResult(null);
    setManualError(null);
  };

  // Phase 1 Update: RUL 2 Inference & Presets
  const executeRul2Inference = async (inputs = rul2Inputs, mode = rul2Mode) => {
    setRul2Loading(true);
    setRul2Error(null);

    const activeFields = (rul2Map?.[mode === 'quick' ? 'quick_mode' : 'full_mode']?.fields || []).filter(
      f => f.available !== false
    );
    const fallbackKeys = mode === 'quick'
      ? ['cycle', 'sensor_4', 'sensor_8', 'sensor_9', 'sensor_11']
      : ['cycle', 'sensor_4', 'sensor_3', 'sensor_2', 'sensor_9', 'sensor_14', 'sensor_8', 'sensor_13', 'sensor_10', 'sensor_11', 'sensor_7', 'sensor_6', 'sensor_12'];

    const requiredKeys = activeFields.length > 0 ? activeFields.map(f => f.key) : fallbackKeys;
    const payloadValues = {};

    for (const key of requiredKeys) {
      const raw = inputs[key];
      const fieldMeta = activeFields.find(f => f.key === key);
      const label = fieldMeta ? fieldMeta.short_name : key;
      if (raw === '' || raw === null || raw === undefined || isNaN(Number(raw))) {
        setRul2Error(`Please enter a valid numeric value for ${label}.`);
        setRul2Loading(false);
        return;
      }
      payloadValues[key] = Number(raw);
    }

    try {
      const res = await fetch(`${API_BASE}/predict-rul2`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mode, values: payloadValues })
      });
      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || 'RUL 2 prediction failed.');
      }
      const data = await res.json();
      setRul2Result(data);
    } catch (err) {
      setRul2Error(err.message);
    } finally {
      setRul2Loading(false);
    }
  };

  const fillRul2HealthySample = () => {
    setRul2IsPlaceholder(false);
    const sample = rul2Map?.samples?.healthy || {
      cycle: 58, sensor_4: 1412.99, sensor_3: 1588.86, sensor_2: 643.08,
      sensor_9: 9060.92, sensor_14: 8139.29, sensor_8: 2388.14, sensor_13: 2388.12,
      sensor_10: 1.30, sensor_11: 47.57, sensor_7: 552.37, sensor_6: 21.61, sensor_12: 520.96
    };
    const next = {};
    Object.entries(sample).forEach(([k, v]) => {
      if (!k.startsWith('_')) next[k] = String(v);
    });
    const merged = { ...rul2Inputs, ...next };
    setRul2Inputs(merged);
    setRul2Error(null);
    executeRul2Inference(merged, rul2Mode);
  };

  const fillRul2WornSample = () => {
    setRul2IsPlaceholder(false);
    const sample = rul2Map?.samples?.worn || {
      cycle: 145, sensor_4: 1421.32, sensor_3: 1602.34, sensor_2: 642.61,
      sensor_9: 9090.27, sensor_14: 8161.98, sensor_8: 2388.17, sensor_13: 2388.17,
      sensor_10: 1.30, sensor_11: 47.78, sensor_7: 553.04, sensor_6: 21.61, sensor_12: 520.60
    };
    const next = {};
    Object.entries(sample).forEach(([k, v]) => {
      if (!k.startsWith('_')) next[k] = String(v);
    });
    const merged = { ...rul2Inputs, ...next };
    setRul2Inputs(merged);
    setRul2Error(null);
    executeRul2Inference(merged, rul2Mode);
  };

  const fillRul2NotesPlaceholder = () => {
    setRul2Mode('quick');
    setRul2IsPlaceholder(true);
    const demo = {
      ...rul2Inputs,
      cycle: '1250',
      sensor_4: '680',
      sensor_8: '91',
      sensor_9: '84',
      sensor_11: '4.8',
    };
    setRul2Inputs(demo);
    setRul2Error(null);
    setRul2Result(null);
  };

  const clearRul2Form = () => {
    setRul2IsPlaceholder(false);
    const cleared = {};
    Object.keys(rul2Inputs).forEach(k => { cleared[k] = ''; });
    setRul2Inputs(cleared);
    setRul2Result(null);
    setRul2Error(null);
  };

  const handleShowOn3D = () => {
    // Synchronize 3D engine sensor values with user's manual inputs
    setSensorValues({
      ...sensorValues,
      sensor_2: parseFloat(manualInputs.sensor_2) || 642.46,
      sensor_3: parseFloat(manualInputs.sensor_3) || 1588.08,
      sensor_4: parseFloat(manualInputs.sensor_4) || 1404.47,
      sensor_7: parseFloat(manualInputs.sensor_7) || 555.14,
      sensor_11: parseFloat(manualInputs.sensor_11) || 47.42,
      sensor_9: parseFloat(manualInputs.sensor_9) || 9064.11,
      sensor_12: parseFloat(manualInputs.sensor_12) || 523.05,
      sensor_17: parseFloat(manualInputs.sensor_17) || 392.57,
      cycle: parseFloat(manualInputs.cycle) || 120
    });
    setActiveTab('dashboard');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  // Run predictions whenever sensorValues change
  const executeInference = async (values = sensorValues) => {
    setRulLoading(true);
    setFailureLoading(true);
    setFailureError(null);

    // Build temporal history window for rolling features
    const historyReadings = [];
    const currentCycle = parseInt(values.cycle) || 100;
    for (let i = 7; i >= 0; i--) {
      const c = Math.max(1, currentCycle - i);
      const noise = i * 0.05;
      historyReadings.push({
        engine_id: 1,
        cycle: c,
        setting_1: Number(values.setting_1),
        sensor_2: Number(values.sensor_2) - noise * 0.2,
        sensor_3: Number(values.sensor_3) - noise * 1.5,
        sensor_4: Number(values.sensor_4) - noise * 2.2,
        sensor_6: Number(values.sensor_6),
        sensor_7: Number(values.sensor_7) + noise * 0.4,
        sensor_8: Number(values.sensor_8),
        sensor_9: Number(values.sensor_9) - noise * 3.0,
        sensor_10: Number(values.sensor_10),
        sensor_11: Number(values.sensor_11) - noise * 0.1,
        sensor_12: Number(values.sensor_12) + noise * 0.3,
        sensor_13: Number(values.sensor_13),
        sensor_14: Number(values.sensor_14) - noise * 2.5,
        sensor_15: Number(values.sensor_15),
        sensor_17: Number(values.sensor_17) - noise * 0.4,
        sensor_20: Number(values.sensor_20) + noise * 0.05,
        sensor_21: Number(values.sensor_21) + noise * 0.03
      });
    }

    try {
      const [rulRes, failRes] = await Promise.all([
        fetch(`${API_BASE}/predict`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ readings: historyReadings })
        }),
        fetch(`${API_BASE}/predict-failure`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ readings: historyReadings })
        })
      ]);

      if (rulRes.ok) setRulResult(await rulRes.json());
      if (failRes.ok) setFailureResult(await failRes.json());
    } catch (err) {
      setFailureError(err.message);
    } finally {
      setRulLoading(false);
      setFailureLoading(false);
    }
  };

  useEffect(() => {
    executeInference(DEMO_PRESETS.watch);
  }, []);

  const handleProfileSelect = (presetKey) => {
    setCurrentProfile(presetKey);
    const selected = DEMO_PRESETS[presetKey];
    setSensorValues(selected);
    executeInference(selected);
  };

  const handleFileUpload = async (e) => {
    e.preventDefault();
    if (!uploadFile) return;
    setUploadLoading(true);
    try {
      const formData = new FormData();
      formData.append('file', uploadFile);
      const res = await fetch(`${API_BASE}/predict-file`, {
        method: 'POST',
        body: formData
      });
      if (res.ok) {
        setUploadResult(await res.json());
      }
    } catch (err) {
      console.error(err);
    } finally {
      setUploadLoading(false);
    }
  };

  return (
    <div className={`min-h-screen flex flex-col font-sans transition-colors duration-200 ${
      theme === 'dark' ? 'bg-[#0a0f1d] text-slate-100' : 'bg-slate-50 text-slate-900'
    }`}>
      {/* Top Aerospace Command Navigation Bar */}
      <header className={`sticky top-0 z-50 backdrop-blur-md border-b transition-colors duration-200 ${
        theme === 'dark' ? 'bg-[#0a0f1d]/90 border-slate-800' : 'bg-white/90 border-slate-200'
      }`}>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          {/* Logo & System Badge */}
          <div className="flex items-center space-x-3 cursor-pointer" onClick={() => setActiveTab('home')}>
            <div className="relative flex items-center justify-center w-10 h-10 rounded-xl bg-gradient-to-tr from-sky-600 to-teal-400 shadow-lg shadow-sky-500/20">
              <Activity className="w-5 h-5 text-white animate-pulse" />
            </div>
            <div>
              <div className="flex items-center space-x-1.5">
                <span className="font-extrabold text-xl tracking-wider">
                  JET<span className="text-sky-500">GUARD</span>
                </span>
                <span className="px-1.5 py-0.5 text-[10px] font-semibold bg-sky-500/10 text-sky-500 rounded border border-sky-500/20">
                  PHASE 2
                </span>
              </div>
              <p className="text-[10px] tracking-widest text-slate-400 uppercase font-mono">
                EHM 3D & Diagnostics
              </p>
            </div>
          </div>

          {/* Desktop Nav Links */}
          <nav className="hidden md:flex items-center space-x-1">
            {[
              { id: 'home', label: 'Home' },
              { id: 'dashboard', label: 'Dashboard (3D Engine)' },
              { id: 'predict', label: 'RUL' },
              { id: 'failure', label: 'Failure' },
              { id: 'results', label: 'Model Results' },
              { id: 'about', label: 'About' },
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`px-3.5 py-2 rounded-lg text-xs font-medium transition-all ${
                  activeTab === tab.id 
                    ? 'bg-sky-500/15 text-sky-500 border border-sky-500/30 shadow-sm' 
                    : theme === 'dark' 
                      ? 'text-slate-400 hover:text-slate-200 hover:bg-slate-800/40' 
                      : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </nav>

          {/* Right Controls: Theme Toggle & Status */}
          <div className="flex items-center space-x-3">
            {/* Theme Toggle Button */}
            <button
              onClick={toggleTheme}
              className={`p-2 rounded-xl border transition ${
                theme === 'dark'
                  ? 'bg-slate-900 border-slate-700 text-amber-400 hover:bg-slate-800'
                  : 'bg-slate-100 border-slate-300 text-slate-700 hover:bg-slate-200'
              }`}
              title={theme === 'dark' ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
            >
              {theme === 'dark' ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
            </button>

            {/* FastAPI Status Pill */}
            <div className={`hidden sm:flex items-center space-x-2 px-3 py-1 rounded-full border text-xs font-mono ${
              theme === 'dark' ? 'bg-slate-900 border-slate-800' : 'bg-slate-100 border-slate-200'
            }`}>
              <span className={`w-2 h-2 rounded-full ${apiOnline ? 'bg-emerald-400' : 'bg-rose-500 animate-ping'}`} />
              <span className="text-slate-400">{apiOnline ? 'FastAPI: Online' : 'FastAPI: Offline'}</span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content Area */}
      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 lg:px-8 py-8">

        {/* ================= VIEW 1: HOME ================= */}
        {activeTab === 'home' && (
          <div className="space-y-12 animate-fadeIn">
            {/* Hero Card */}
            <div className={`relative overflow-hidden rounded-3xl aerospace-card p-8 md:p-12 border ${
              theme === 'dark' ? 'border-sky-500/20' : 'border-slate-200 bg-white shadow-xl'
            }`}>
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center relative z-10">
                <div className="lg:col-span-7 space-y-6">
                  <div className="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-sky-500/10 border border-sky-500/30 text-sky-500 text-xs font-semibold uppercase tracking-wider">
                    <Sparkles className="w-3.5 h-3.5" />
                    <span>Phase 2: 3D Engine Health Monitoring & Failure Triage</span>
                  </div>

                  <h1 className="text-4xl sm:text-5xl font-extrabold tracking-tight leading-tight">
                    Predict jet engine failure <span className="text-transparent bg-clip-text bg-gradient-to-r from-sky-400 to-teal-400">before it happens.</span>
                  </h1>

                  <p className={`text-base sm:text-lg max-w-2xl font-normal leading-relaxed ${
                    theme === 'dark' ? 'text-slate-300' : 'text-slate-600'
                  }`}>
                    JetGuard combines <strong>Remaining Useful Life (RUL) regression</strong> and 
                    <strong> high-recall failure classification</strong> with an interactive 
                    <strong> 3D Engine Cutaway</strong> mapping 8 diagnostic sensor groups along the gas path.
                  </p>

                  <div className="flex flex-wrap gap-4 pt-2">
                    <button
                      onClick={() => setActiveTab('dashboard')}
                      className="px-6 py-3 rounded-xl font-semibold text-sm bg-gradient-to-r from-sky-500 to-teal-500 text-white shadow-lg shadow-sky-500/25 hover:from-sky-400 hover:to-teal-400 transition flex items-center space-x-2"
                    >
                      <span>Explore 3D Dashboard</span>
                      <ChevronRight className="w-4 h-4" />
                    </button>
                    <button
                      onClick={() => setActiveTab('failure')}
                      className={`px-6 py-3 rounded-xl font-semibold text-sm border transition flex items-center space-x-2 ${
                        theme === 'dark' ? 'bg-slate-800/80 hover:bg-slate-800 border-slate-700 text-slate-200' : 'bg-slate-100 hover:bg-slate-200 border-slate-300 text-slate-800'
                      }`}
                    >
                      <ShieldCheck className="w-4 h-4 text-sky-500" />
                      <span>Diagnose Failure Causes</span>
                    </button>
                  </div>

                  {/* Benchmark Stat Badges */}
                  <div className={`grid grid-cols-3 gap-4 pt-4 border-t ${theme === 'dark' ? 'border-slate-800' : 'border-slate-200'}`}>
                    <div>
                      <div className="text-2xl font-bold font-mono">11.57 cyc</div>
                      <div className="text-xs text-slate-400">Champion Test RMSE</div>
                    </div>
                    <div>
                      <div className="text-2xl font-bold font-mono text-teal-500">95.3%</div>
                      <div className="text-xs text-slate-400">Failure Recall (Critical)</div>
                    </div>
                    <div>
                      <div className="text-2xl font-bold font-mono text-sky-500">41.7 cyc</div>
                      <div className="text-xs text-slate-400">Average Warning Lead</div>
                    </div>
                  </div>
                </div>

                {/* Animated Turbine Rotor HUD */}
                <div className="lg:col-span-5 flex justify-center">
                  <div className="relative w-72 h-72 sm:w-80 sm:h-80 flex items-center justify-center">
                    <div className="absolute inset-0 rounded-full border border-sky-500/20 border-dashed animate-spin-slow" />
                    <div className="absolute inset-4 rounded-full border border-teal-500/20" />
                    <div className="absolute inset-10 rounded-full border border-sky-500/30" />
                    <svg className="w-48 h-48 animate-spin-slow text-sky-500/90 drop-shadow-[0_0_15px_rgba(56,189,248,0.5)]" viewBox="0 0 100 100" fill="currentColor">
                      <circle cx="50" cy="50" r="14" fill="#0f172a" stroke="#38bdf8" strokeWidth="2" />
                      <circle cx="50" cy="50" r="6" fill="#38bdf8" />
                      {[0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330].map(deg => (
                        <path
                          key={deg}
                          d="M 50 50 Q 56 30 50 8 Q 44 30 50 50"
                          transform={`rotate(${deg} 50 50)`}
                          fill="currentColor"
                          opacity="0.85"
                        />
                      ))}
                    </svg>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* ================= VIEW 2: DASHBOARD (3D ENGINE VIEW) ================= */}
        {activeTab === 'dashboard' && (
          <div className="space-y-6 animate-fadeIn">
            <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 pb-4 border-b border-slate-700/60">
              <div>
                <h1 className="text-2xl sm:text-3xl font-extrabold flex items-center space-x-2">
                  <Compass className="w-6 h-6 text-sky-500" />
                  <span>3D Turbofan Engine</span>
                </h1>
              </div>

              <div className="flex flex-wrap items-center gap-3">
                <button
                  onClick={() => setActiveTab('predict')}
                  className="px-5 py-2.5 rounded-xl font-semibold text-sm bg-gradient-to-r from-sky-500 to-teal-500 text-white shadow-lg shadow-sky-500/20 hover:from-sky-400 hover:to-teal-400 transition flex items-center space-x-2"
                >
                  <Gauge className="w-4 h-4" />
                  <span>RUL Prediction</span>
                </button>
                <button
                  onClick={() => setActiveTab('failure')}
                  className="px-5 py-2.5 rounded-xl font-semibold text-sm bg-gradient-to-r from-rose-500 to-amber-500 text-white shadow-lg shadow-rose-500/20 hover:from-rose-400 hover:to-amber-400 transition flex items-center space-x-2"
                >
                  <ShieldCheck className="w-4 h-4" />
                  <span>Failure Prediction</span>
                </button>
              </div>
            </div>

            <div className="w-full">
              <Turbofan3D
                sensorValues={sensorValues}
                sensorMap={sensorMap}
                status={failureResult?.status || 'Watch'}
                failureProb={failureResult?.failure_probability || 35.0}
                theme={theme}
              />
            </div>
          </div>
        )}

        {/* ================= VIEW 3: PREDICT RUL (PHASE 1 + RUL 2 MANUAL) ================= */}
        {activeTab === 'predict' && (
          <div className="space-y-8 animate-fadeIn">
            <div className="pb-4 border-b border-slate-700/60 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <h1 className="text-2xl sm:text-3xl font-extrabold flex items-center space-x-2">
                  <Gauge className="w-6 h-6 text-sky-500" />
                  <span>Remaining Useful Life (RUL) Prognostics</span>
                </h1>
                <p className="text-xs sm:text-sm text-slate-400">
                  Choose between manual single-reading key parameters (RUL 2) or full sensor history (RUL 1).
                </p>
              </div>

              {/* Sub-tab Switcher: RUL 2 vs RUL 1 */}
              <div className={`inline-flex rounded-xl p-1 border ${
                theme === 'dark' ? 'bg-slate-900 border-slate-800' : 'bg-slate-100 border-slate-200'
              }`}>
                <button
                  onClick={() => setRulSubTab('rul2')}
                  className={`px-3.5 py-2 rounded-lg text-xs font-bold transition ${
                    rulSubTab === 'rul2'
                      ? 'bg-sky-500 text-white shadow'
                      : 'text-slate-400 hover:text-sky-400'
                  }`}
                >
                  RUL 2 (Manual Key Parameters)
                </button>
                <button
                  onClick={() => setRulSubTab('rul1')}
                  className={`px-3.5 py-2 rounded-lg text-xs font-bold transition ${
                    rulSubTab === 'rul1'
                      ? 'bg-sky-500 text-white shadow'
                      : 'text-slate-400 hover:text-sky-400'
                  }`}
                >
                  RUL 1 (Full Sensor History)
                </button>
              </div>
            </div>

            {/* SUB-TAB A: RUL 2 MANUAL KEY PARAMETERS */}
            {rulSubTab === 'rul2' && (
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
                {/* Left Column: Quick/Full Toggle & Key Parameter Inputs */}
                <div className="lg:col-span-7 space-y-5">
                  <div className="aerospace-card p-6 rounded-2xl border border-slate-700/60 space-y-5">
                    {/* Quick vs Full Mode Toggle */}
                    <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-slate-700/60">
                      <div>
                        <h3 className="font-bold text-base flex items-center space-x-2">
                          <Sliders className="w-4 h-4 text-sky-500" />
                          <span>RUL 2 Key Engine Parameters</span>
                        </h3>
                        <p className="text-[11px] text-slate-400">
                          Single-reading supervised regression (no rolling history required).
                        </p>
                      </div>

                      <div className={`inline-flex rounded-lg p-1 border ${
                        theme === 'dark' ? 'bg-slate-950 border-slate-800' : 'bg-slate-100 border-slate-200'
                      }`}>
                        <button
                          onClick={() => { setRul2Mode('quick'); setRul2Error(null); }}
                          className={`px-3 py-1.5 rounded-md text-xs font-bold transition ${
                            rul2Mode === 'quick'
                              ? 'bg-teal-500 text-white shadow'
                              : 'text-slate-400 hover:text-teal-400'
                          }`}
                        >
                          Quick (5 values)
                        </button>
                        <button
                          onClick={() => { setRul2Mode('full'); setRul2Error(null); }}
                          className={`px-3 py-1.5 rounded-md text-xs font-bold transition ${
                            rul2Mode === 'full'
                              ? 'bg-teal-500 text-white shadow'
                              : 'text-slate-400 hover:text-teal-400'
                          }`}
                        >
                          Full ({rul2Map?.full_mode?.feature_columns?.length || 13} available)
                        </button>
                      </div>
                    </div>

                    {/* Substitution Notice for Quick Mode */}
                    {rul2Mode === 'quick' && (
                      <div className={`p-3 rounded-xl border text-xs flex items-start space-x-2.5 ${
                        theme === 'dark'
                          ? 'bg-sky-500/10 border-sky-500/30 text-sky-200'
                          : 'bg-sky-50 border-sky-200 text-sky-900'
                      }`}>
                        <Info className="w-4 h-4 text-sky-500 shrink-0 mt-0.5" />
                        <div>
                          <span className="font-bold">Dataset Substitution (Vibration → Ps30): </span>
                          <span>
                            NASA C-MAPSS FD003 has no Vibration sensor, so Quick Mode automatically substitutes{' '}
                            <code className="font-mono font-bold">Ps30 (sensor_11, HPC Static Pressure)</code>{' '}
                            — the strongest RUL predictor in the dataset (<code className="font-mono">r = -0.8045</code>).
                          </span>
                        </div>
                      </div>
                    )}

                    {/* Preset Action Buttons */}
                    <div className="flex flex-wrap items-center gap-2">
                      <button
                        onClick={fillRul2HealthySample}
                        className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-500/15 text-emerald-500 border border-emerald-500/30 hover:bg-emerald-500/25 transition"
                      >
                        Fill healthy sample
                      </button>
                      <button
                        onClick={fillRul2WornSample}
                        className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-500/15 text-rose-500 border border-rose-500/30 hover:bg-rose-500/25 transition"
                      >
                        Fill worn sample
                      </button>
                      <button
                        onClick={clearRul2Form}
                        className={`px-3 py-1.5 rounded-lg text-xs font-semibold border transition ${
                          theme === 'dark'
                            ? 'bg-slate-800 border-slate-700 text-slate-300 hover:bg-slate-700'
                            : 'bg-slate-100 border-slate-300 text-slate-700 hover:bg-slate-200'
                        }`}
                      >
                        Clear
                      </button>
                      <button
                        onClick={fillRul2NotesPlaceholder}
                        title="Loads non-C-MAPSS demo units from notes as a placeholder test"
                        className={`px-3 py-1.5 rounded-lg text-xs font-medium border transition ${
                          theme === 'dark'
                            ? 'bg-amber-500/10 border-amber-500/30 text-amber-300 hover:bg-amber-500/20'
                            : 'bg-amber-50 border-amber-200 text-amber-700 hover:bg-amber-100'
                        }`}
                      >
                        Notes Demo Placeholder
                      </button>
                    </div>

                    {rul2IsPlaceholder && (
                      <div className="p-3 rounded-xl border border-amber-500/40 bg-amber-500/10 text-xs text-amber-400">
                        <strong>Demo Placeholder Loaded:</strong> Cycles 1250, EGT 680, N1 91, N2 84, Vibration 4.8 (from notes). These use non-C-MAPSS units and are only for testing out-of-range warnings — click <em>Fill healthy sample</em> or <em>Fill worn sample</em> for real FD003 readings.
                      </div>
                    )}

                    {/* Input Grid */}
                    <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                      {(rul2Map?.[rul2Mode === 'quick' ? 'quick_mode' : 'full_mode']?.fields || []).map(field => {
                        const isAvailable = field.available !== false;
                        const valStr = rul2Inputs[field.key] ?? '';
                        const numVal = Number(valStr);
                        const trainRanges = rul2Mode === 'quick'
                          ? (rul2Map?.quick_training_ranges || {})
                          : (rul2Map?.full_training_ranges || {});
                        const rng = trainRanges[field.key] || { min: field.min, max: field.max };
                        const outOfRange = isAvailable && valStr !== '' && !isNaN(numVal) && rng && (numVal < rng.min || numVal > rng.max);

                        return (
                          <div
                            key={field.key}
                            className={`p-3.5 rounded-xl border transition ${
                              !isAvailable
                                ? (theme === 'dark' ? 'bg-slate-900/30 border-slate-800/60 opacity-60' : 'bg-slate-100/70 border-slate-200 opacity-65')
                                : outOfRange
                                ? 'border-rose-500 bg-rose-500/10'
                                : (theme === 'dark' ? 'bg-slate-900/60 border-slate-800' : 'bg-white border-slate-200')
                            }`}
                          >
                            <div className="flex items-start justify-between gap-2 mb-1">
                              <div>
                                <div className={`text-xs font-bold ${theme === 'dark' ? 'text-slate-100' : 'text-slate-800'}`}>
                                  {field.label}
                                </div>
                                {field.substituted_for && (
                                  <span className="inline-block mt-0.5 text-[10px] font-mono px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-400 border border-sky-500/30">
                                    Substitutes missing {field.substituted_for}
                                  </span>
                                )}
                              </div>
                              <span className={`text-[10px] font-mono px-1.5 py-0.5 rounded shrink-0 ${
                                theme === 'dark' ? 'bg-slate-800 text-slate-300' : 'bg-slate-100 text-slate-600'
                              }`}>
                                {field.unit || 'val'}
                              </span>
                            </div>

                            <p className="text-[11px] text-slate-400 mb-2 leading-snug">
                              {field.why_it_matters}
                            </p>

                            {isAvailable ? (
                              <>
                                <input
                                  type="number"
                                  step="any"
                                  value={valStr}
                                  placeholder={`Typical: ${rng?.min ?? field.min} – ${rng?.max ?? field.max} ${field.unit || ''}`}
                                  onChange={(e) => {
                                    setRul2IsPlaceholder(false);
                                    setRul2Inputs({ ...rul2Inputs, [field.key]: e.target.value });
                                  }}
                                  className={`w-full rounded-lg px-3 py-1.5 text-sm font-mono focus:outline-none transition ${
                                    outOfRange
                                      ? (theme === 'dark'
                                          ? 'bg-slate-950 border-2 border-rose-500 ring-2 ring-rose-500/25 text-rose-200 focus:border-rose-500'
                                          : 'bg-rose-50/40 border-2 border-rose-500 ring-2 ring-rose-500/20 text-rose-900 focus:border-rose-500')
                                      : (theme === 'dark'
                                          ? 'bg-slate-950 border border-slate-700 text-white placeholder-slate-500 focus:border-sky-400'
                                          : 'bg-white border border-slate-300 text-slate-900 placeholder-slate-400 focus:border-sky-400')
                                  }`}
                                />
                                <div className="flex items-center justify-between mt-1 text-[10px] font-mono">
                                  <span className="text-slate-400">Range: [{rng?.min} – {rng?.max}]</span>
                                  {outOfRange && (
                                    <span className="text-rose-500 font-bold flex items-center space-x-1">
                                      <span>⚠ NEED MAINTENANCE</span>
                                    </span>
                                  )}
                                </div>
                              </>
                            ) : (
                              <div className={`w-full border border-dashed rounded-lg px-3 py-2 text-xs font-mono cursor-not-allowed ${
                                theme === 'dark'
                                  ? 'bg-slate-950/60 border-slate-800 text-slate-500'
                                  : 'bg-slate-100 border-slate-300 text-slate-500'
                              }`}>
                                Not available in this dataset
                              </div>
                            )}
                          </div>
                        );
                      })}
                    </div>

                    {(() => {
                      const fieldsList = (rul2Map?.[rul2Mode === 'quick' ? 'quick_mode' : 'full_mode']?.fields || []).filter(f => f.available !== false);
                      const trainRanges = rul2Mode === 'quick' ? (rul2Map?.quick_training_ranges || {}) : (rul2Map?.full_training_ranges || {});
                      const oorFields = fieldsList.filter(f => {
                        const v = rul2Inputs[f.key];
                        const n = Number(v);
                        const rng = trainRanges[f.key] || { min: f.min, max: f.max };
                        return v !== '' && v !== undefined && !isNaN(n) && rng && (n < rng.min || n > rng.max);
                      });
                      return oorFields.length > 0 ? (
                        <div className="p-3 rounded-xl border-2 border-rose-500/70 bg-rose-500/10 text-xs text-rose-400 flex items-start space-x-2">
                          <AlertTriangle className="w-4 h-4 text-rose-500 shrink-0 mt-0.5" />
                          <span>
                            <strong>Maintenance Alert:</strong> {oorFields.map(f => f.short_name).join(', ')} {oorFields.length === 1 ? 'is' : 'are'} outside the safe operating range — <strong>Need Maintenance inspection recommended</strong>.
                          </span>
                        </div>
                      ) : null;
                    })()}

                    {rul2Error && (
                      <div className="p-3 rounded-xl border border-rose-500/40 bg-rose-500/10 text-xs text-rose-400 flex items-center space-x-2">
                        <AlertCircle className="w-4 h-4 shrink-0" />
                        <span>{rul2Error}</span>
                      </div>
                    )}

                    <div className="pt-2 flex justify-end">
                      <button
                        onClick={() => executeRul2Inference(rul2Inputs, rul2Mode)}
                        disabled={rul2Loading}
                        className="px-6 py-2.5 rounded-xl font-semibold text-sm bg-gradient-to-r from-sky-500 to-teal-500 text-white shadow-lg shadow-sky-500/20 hover:from-sky-400 hover:to-teal-400 transition flex items-center space-x-2 disabled:opacity-60"
                      >
                        {rul2Loading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Gauge className="w-4 h-4" />}
                        <span>Predict RUL</span>
                      </button>
                    </div>
                  </div>
                </div>

                {/* Right Column: Animated RUL 2 Gauge, Range, SHAP Bars & Reliability */}
                <div className="lg:col-span-5 space-y-6">
                  {rul2Loading ? (
                    <div className="aerospace-card p-8 rounded-2xl border border-slate-700/60 text-center space-y-3 text-slate-400">
                      <RefreshCw className="w-8 h-8 animate-spin mx-auto text-sky-500" />
                      <p className="text-xs">Computing RUL 2 single-reading prediction and SHAP attribution...</p>
                    </div>
                  ) : rul2Result ? (
                    <div className={`aerospace-card-glow p-6 rounded-2xl border space-y-5 ${
                      rul2Result.health_status === 'Critical'
                        ? 'border-rose-500/50'
                        : rul2Result.health_status === 'Watch'
                        ? 'border-amber-500/50'
                        : 'border-emerald-500/50'
                    } ${theme === 'dark' ? 'bg-slate-900/90 text-slate-100' : 'bg-white text-slate-800'}`}>
                      {/* Header & Status Badge */}
                      <div className="flex items-center justify-between pb-3 border-b border-slate-700/60">
                        <div>
                          <span className="text-xs uppercase font-mono text-slate-400 block">
                            RUL 2 Output ({rul2Result.mode.toUpperCase()} MODE)
                          </span>
                        </div>
                        <span className={`px-3 py-1 rounded-full text-xs font-bold border ${rul2Result.badge_class}`}>
                          {rul2Result.health_status}
                        </span>
                      </div>

                      {/* Animated Circular SVG Gauge */}
                      <div className="flex flex-col items-center justify-center py-2">
                        {(() => {
                          const cap = rul2Result.rul_cap || 125;
                          const pct = Math.max(0, Math.min(1, rul2Result.rul_cycles / cap));
                          const radius = 64;
                          const circ = 2 * Math.PI * radius;
                          const strokeDashoffset = circ * (1 - pct);
                          const strokeColor =
                            rul2Result.health_status === 'Critical'
                              ? '#f43f5e'
                              : rul2Result.health_status === 'Watch'
                              ? '#f59e0b'
                              : '#10b981';

                          return (
                            <div className="relative flex items-center justify-center w-44 h-44">
                              <svg className="w-44 h-44 -rotate-90" viewBox="0 0 160 160">
                                <circle
                                  cx="80"
                                  cy="80"
                                  r={radius}
                                  fill="transparent"
                                  stroke={theme === 'dark' ? '#1e293b' : '#e2e8f0'}
                                  strokeWidth="12"
                                />
                                <circle
                                  cx="80"
                                  cy="80"
                                  r={radius}
                                  fill="transparent"
                                  stroke={strokeColor}
                                  strokeWidth="12"
                                  strokeLinecap="round"
                                  strokeDasharray={circ}
                                  strokeDashoffset={strokeDashoffset}
                                  style={{ transition: 'stroke-dashoffset 0.8s ease-out' }}
                                />
                              </svg>
                              <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
                                <span className={`text-4xl font-extrabold font-mono ${
                                  theme === 'dark' ? 'text-white' : 'text-slate-900'
                                }`}>
                                  {Math.round(rul2Result.rul_cycles)}
                                </span>
                                <span className="text-[10px] font-mono uppercase tracking-wider text-slate-400">
                                  cycles remaining
                                </span>
                              </div>
                            </div>
                          );
                        })()}

                        {rul2Result.rul_range && (
                          <div className="mt-1 px-3 py-1 rounded-lg text-xs font-mono bg-sky-500/10 text-sky-400 border border-sky-500/30">
                            Expected range: {Math.round(rul2Result.rul_range[0])} – {Math.round(rul2Result.rul_range[1])} cycles (80% interval)
                          </div>
                        )}
                      </div>

                      {/* Soft Out-Of-Range Warnings */}
                      {rul2Result.out_of_range_warnings && rul2Result.out_of_range_warnings.length > 0 && (
                        <div className="p-3 rounded-xl border border-amber-500/40 bg-amber-500/10 text-xs text-amber-400 space-y-1">
                          <div className="font-bold flex items-center space-x-1.5">
                            <AlertTriangle className="w-4 h-4 shrink-0" />
                            <span>Outside Training Range Warning</span>
                          </div>
                          {rul2Result.out_of_range_warnings.map((w, idx) => (
                            <p key={idx} className="text-[11px] leading-snug">{w}</p>
                          ))}
                        </div>
                      )}

                      {/* Recommendation */}
                      <div className={`p-3.5 rounded-xl border text-xs space-y-1 ${
                        theme === 'dark' ? 'bg-slate-950/70 border-slate-800' : 'bg-slate-50 border-slate-200'
                      }`}>
                        <div className="font-bold text-sky-400">Maintenance Guidance:</div>
                        <p className={theme === 'dark' ? 'text-slate-300' : 'text-slate-600'}>
                          {rul2Result.recommendation}
                        </p>
                      </div>

                      {/* SHAP Parameter Contributions */}
                      {rul2Result.shap_contributions && rul2Result.shap_contributions.length > 0 && (
                        <div className="space-y-2.5 pt-2 border-t border-slate-700/60">
                          <div className="flex items-center justify-between">
                            <span className={`text-xs font-bold ${theme === 'dark' ? 'text-slate-200' : 'text-slate-700'}`}>
                              Parameter Contributions (SHAP, in cycles)
                            </span>
                            <span className="text-[10px] font-mono text-slate-400">
                              Green = extends RUL | Red = reduces RUL
                            </span>
                          </div>
                          {(() => {
                            const maxAbs = Math.max(
                              1,
                              ...rul2Result.shap_contributions.map(c => Math.abs(c.shap_cycles || 0))
                            );
                            return rul2Result.shap_contributions.slice(0, 8).map((c, idx) => {
                              const isPositive = c.shap_cycles >= 0;
                              const barWidth = Math.max(6, (Math.abs(c.shap_cycles) / maxAbs) * 100);
                              return (
                                <div key={idx} className="space-y-1">
                                  <div className="flex items-center justify-between text-[11px] font-mono">
                                    <span className={theme === 'dark' ? 'text-slate-300' : 'text-slate-700'}>
                                      {c.short_name}{' '}
                                      <span className="text-slate-400">({c.user_value} {c.unit})</span>
                                    </span>
                                    <span className={isPositive ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold'}>
                                      {isPositive ? `+${c.shap_cycles.toFixed(1)}` : c.shap_cycles.toFixed(1)} cyc
                                    </span>
                                  </div>
                                  <div className={`w-full h-2 rounded-full overflow-hidden ${
                                    theme === 'dark' ? 'bg-slate-800' : 'bg-slate-200'
                                  }`}>
                                    <div
                                      className={`h-full rounded-full transition-all duration-700 ${
                                        isPositive ? 'bg-emerald-500' : 'bg-rose-500'
                                      }`}
                                      style={{ width: `${barWidth}%` }}
                                    />
                                  </div>
                                </div>
                              );
                            });
                          })()}
                        </div>
                      )}

                      {/* Optional External API Second Opinion */}
                      {rul2Result.api_second_opinion && rul2Result.api_second_opinion.active && (
                        <div className={`p-3.5 rounded-xl border text-xs space-y-1.5 ${
                          theme === 'dark' ? 'bg-indigo-500/10 border-indigo-500/30' : 'bg-indigo-50 border-indigo-200'
                        }`}>
                          <div className="flex items-center justify-between">
                            <span className="font-bold text-indigo-400 flex items-center space-x-1.5">
                              <Sparkles className="w-3.5 h-3.5" />
                              <span>AI Second Opinion ({rul2Result.api_second_opinion.powered_by})</span>
                            </span>
                            <span className="font-mono font-bold text-indigo-300">
                              ~{rul2Result.api_second_opinion.estimated_rul_cycles} cyc ({rul2Result.api_second_opinion.evaluated_status})
                            </span>
                          </div>
                          <p className={theme === 'dark' ? 'text-slate-300' : 'text-slate-700'}>
                            {rul2Result.api_second_opinion.expert_analysis}
                          </p>
                          <div className="text-[11px] font-mono text-indigo-400">
                            Action: {rul2Result.api_second_opinion.action_plan} ({rul2Result.api_second_opinion.consensus})
                          </div>
                        </div>
                      )}

                      {/* Model Reliability & Test Error Note */}
                      <div className="text-[11px] text-slate-400 font-mono space-y-1 pt-2 border-t border-slate-700/60">
                        <div className="text-sky-400 font-semibold">
                          Typical error about +/- {rul2Result.typical_error_rmse} cycles (Test RMSE)
                        </div>
                        <div>
                          Model: {rul2Result.local_model_name} | Test MAE: {rul2Result.test_mae} cyc | R²: {rul2Result.test_r2} | Cap: {rul2Result.rul_cap} cyc
                        </div>
                        {rul2Result.comparison_vs_phase1?.summary && (
                          <div className="text-[10px] text-slate-400">
                            {rul2Result.comparison_vs_phase1.summary}
                          </div>
                        )}
                      </div>
                    </div>
                  ) : (
                    <div className="aerospace-card p-8 rounded-2xl border border-slate-700/60 text-center space-y-3 text-slate-400">
                      <Gauge className="w-10 h-10 mx-auto text-slate-400 opacity-50" />
                      <p className="text-xs">
                        Enter the key engine values on the left (or click <strong>Fill healthy sample</strong> / <strong>Fill worn sample</strong>) and press <strong>Predict RUL</strong>.
                      </p>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* SUB-TAB B: EXISTING RUL 1 (FULL SENSOR HISTORY) */}
            {rulSubTab === 'rul1' && (
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
                {/* Telemetry Input Form */}
                <div className="lg:col-span-7 aerospace-card p-6 rounded-2xl border border-slate-700/60 space-y-6">
                  <div className="flex items-center justify-between border-b border-slate-700/60 pb-3">
                    <h3 className="font-bold text-base flex items-center space-x-2">
                      <Sliders className="w-4 h-4 text-sky-500" />
                      <span>Turbofan Sensor Telemetry Channels (Full History)</span>
                    </h3>
                    <span className="text-xs font-mono text-slate-400">Cycle: {sensorValues.cycle}</span>
                  </div>

                  <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
                    {[
                      { label: 'T24 (LPC Temp [°R])', key: 'sensor_2', min: 640.84, max: 645.11 },
                      { label: 'T30 (HPC Temp [°R])', key: 'sensor_3', min: 1564.3, max: 1615.39 },
                      { label: 'T50 (LPT Temp [°R])', key: 'sensor_4', min: 1377.06, max: 1441.16 },
                      { label: 'P30 (HPC Press [psia])', key: 'sensor_7', min: 549.61, max: 570.49 },
                      { label: 'Ps30 (Static Press [psia])', key: 'sensor_11', min: 46.69, max: 48.44 },
                      { label: 'Nc (Core Speed [rpm])', key: 'sensor_9', min: 9017.98, max: 9234.35 },
                      { label: 'NRc (Corrected Nc [rpm])', key: 'sensor_14', min: 8099.68, max: 8290.55 },
                      { label: 'phi (Fuel Flow Ratio)', key: 'sensor_12', min: 517.77, max: 537.4 },
                      { label: 'htBleed (Bleed Enthalpy)', key: 'sensor_17', min: 388.0, max: 399.0 },
                    ].map(field => {
                      const val = sensorValues[field.key];
                      const numVal = Number(val);
                      const isOor = val !== '' && val !== undefined && !isNaN(numVal) && (numVal < field.min || numVal > field.max);
                      return (
                        <div key={field.key}>
                          <label className="block text-[11px] font-mono text-slate-400 mb-1">{field.label}</label>
                          <input
                            type="number"
                            step="0.01"
                            value={sensorValues[field.key] ?? ''}
                            onChange={(e) => setSensorValues({ ...sensorValues, [field.key]: e.target.value === '' ? '' : parseFloat(e.target.value) })}
                            className={`w-full rounded-lg px-3 py-2 text-sm font-mono focus:outline-none transition ${
                              isOor
                                ? (theme === 'dark'
                                    ? 'bg-slate-900 border-2 border-rose-500 ring-2 ring-rose-500/25 text-rose-200 focus:border-rose-500'
                                    : 'bg-rose-50/40 border-2 border-rose-500 ring-2 ring-rose-500/20 text-rose-900 focus:border-rose-500')
                                : (theme === 'dark'
                                    ? 'bg-slate-900 border border-slate-700 text-white focus:border-sky-400'
                                    : 'bg-white border border-slate-300 text-slate-900 focus:border-sky-400')
                            }`}
                          />
                          <div className="mt-1 flex items-center justify-between text-[10px] font-mono">
                            <span className="text-slate-400">[{field.min}–{field.max}]</span>
                            {isOor && <span className="text-rose-500 font-bold">⚠ NEED MAINTENANCE</span>}
                          </div>
                        </div>
                      );
                    })}
                  </div>

                  <div className="pt-2 flex justify-end">
                    <button
                      onClick={() => executeInference(sensorValues)}
                      disabled={rulLoading}
                      className="px-6 py-2.5 rounded-xl font-semibold text-sm bg-gradient-to-r from-sky-500 to-teal-500 text-white shadow-lg shadow-sky-500/20 hover:from-sky-400 hover:to-teal-400 transition flex items-center space-x-2"
                    >
                      {rulLoading ? <RefreshCw className="w-4 h-4 animate-spin" /> : <Gauge className="w-4 h-4" />}
                      <span>Calculate Remaining Useful Life</span>
                    </button>
                  </div>
                </div>

                {/* RUL Output Card */}
                <div className="lg:col-span-5 space-y-6">
                  {rulResult && (
                    <div className={`aerospace-card-glow p-6 rounded-2xl border border-sky-500/40 space-y-6 ${
                      theme === 'dark' ? 'bg-slate-900/90 text-slate-100' : 'bg-white text-slate-800'
                    }`}>
                      <div className="flex items-center justify-between pb-3 border-b border-slate-700/60">
                        <span className="text-xs uppercase font-mono text-slate-400">RUL Output</span>
                        <span className={`px-2.5 py-1 rounded-full text-xs font-semibold border ${rulResult.badge_class}`}>
                          {rulResult.health_status}
                        </span>
                      </div>

                      <div className="flex flex-col items-center justify-center text-center py-4">
                        <div className={`text-5xl font-extrabold font-mono ${
                          theme === 'dark' ? 'text-white' : 'text-slate-900'
                        }`}>
                          {rulResult.predicted_rul}
                        </div>
                        <span className="text-xs font-mono text-slate-400 uppercase tracking-widest mt-1">
                          CYCLES REMAINING
                        </span>
                        {rulResult.prediction_range && (
                          <span className="text-xs font-mono text-sky-400 mt-2 px-2.5 py-1 rounded bg-sky-500/10 border border-sky-500/20">
                            {rulResult.prediction_range}
                          </span>
                        )}
                      </div>

                      <div className={`p-4 rounded-xl border text-xs space-y-1 ${
                        theme === 'dark' ? 'bg-slate-900/80 border-slate-800' : 'bg-slate-50 border-slate-200'
                      }`}>
                        <div className="font-bold text-slate-300">Model Recommendation:</div>
                        <p className="text-slate-400">{rulResult.recommendation}</p>
                      </div>

                      <div className="text-[11px] text-slate-400 font-mono space-y-1">
                        <div>Algorithm: {rulResult.model_used}</div>
                        <div>Confidence: {rulResult.confidence_note}</div>
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {/* ================= VIEW 4: PREDICT FAILURE (PHASE 2) ================= */}
        {activeTab === 'failure' && (
          <div className="space-y-8 animate-fadeIn">
            {/* Header with Mode Switcher */}
            <div className="pb-4 border-b border-slate-700/60 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <h1 className="text-2xl sm:text-3xl font-extrabold flex items-center space-x-2">
                  <ShieldCheck className="w-6 h-6 text-sky-500" />
                  <span>Engine Failure Prediction (Percentage Risk)</span>
                </h1>
                <p className="text-xs sm:text-sm text-slate-400 mt-1">
                  Manual-entry single-reading telemetry evaluation with calibrated probability (0–100%) and SHAP factor attribution.
                </p>
              </div>

              {/* Mode Toggle Pill */}
              <div className="flex items-center space-x-2 bg-slate-800/80 p-1 rounded-xl border border-slate-700 self-start sm:self-auto">
                <button
                  onClick={() => setFailureTabMode('manual')}
                  className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition ${
                    failureTabMode === 'manual'
                      ? 'bg-sky-500 text-white shadow'
                      : 'text-slate-400 hover:text-white'
                  }`}
                >
                  Manual Sensor Entry
                </button>
                <button
                  onClick={() => setFailureTabMode('batch_history')}
                  className={`px-3 py-1.5 rounded-lg text-xs font-semibold transition ${
                    failureTabMode === 'batch_history'
                      ? 'bg-sky-500 text-white shadow'
                      : 'text-slate-400 hover:text-white'
                  }`}
                >
                  Advanced: Flight History / CSV
                </button>
              </div>
            </div>

            {/* TAB CONTENT: MANUAL ENTRY MODE */}
            {failureTabMode === 'manual' && (
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
                {/* 1. INPUT FORM (7 Cols) */}
                <div className="lg:col-span-7 space-y-6">
                  <div className={`p-6 rounded-2xl border space-y-6 ${
                    theme === 'dark' ? 'aerospace-card border-slate-700/60' : 'bg-white border-slate-200 shadow-sm'
                  }`}>
                    {/* Form Header & Action Buttons */}
                    <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-4 border-b border-slate-700/60">
                      <div>
                        <h3 className="font-bold text-sm">8 Diagnostic Sensor Inputs</h3>
                        <p className="text-xs text-slate-400">Current instantaneous engine telemetry snapshot</p>
                      </div>

                      <div className="flex flex-wrap items-center gap-2">
                        <button
                          type="button"
                          onClick={fillHealthySample}
                          className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 hover:bg-emerald-500/25 transition"
                        >
                          Fill sample (healthy)
                        </button>
                        <button
                          type="button"
                          onClick={fillFaultySample}
                          className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-rose-500/15 text-rose-400 border border-rose-500/30 hover:bg-rose-500/25 transition"
                        >
                          Fill sample (faulty)
                        </button>
                        <button
                          type="button"
                          onClick={clearManualForm}
                          className="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 text-slate-400 border border-slate-700 hover:text-white transition"
                        >
                          Clear
                        </button>
                      </div>
                    </div>

                    {/* Validation Error Banner */}
                    {manualError && (
                      <div className="p-3.5 rounded-xl bg-rose-500/15 border border-rose-500/30 text-rose-400 text-xs flex items-center space-x-2">
                        <AlertCircle className="w-4 h-4 flex-shrink-0" />
                        <span>{manualError}</span>
                      </div>
                    )}

                    {/* Form Grid */}
                    <form onSubmit={(e) => { e.preventDefault(); executeManualInference(); }} className="space-y-4">
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                        {SENSOR_SPECS.map((spec) => {
                          const val = manualInputs[spec.key];
                          const numVal = parseFloat(val);
                          const isOutOfRange = !isNaN(numVal) && (numVal < spec.min || numVal > spec.max);

                          return (
                            <div
                              key={spec.key}
                              className={`p-3.5 rounded-xl border text-xs space-y-2 transition ${
                                isOutOfRange
                                  ? (theme === 'dark' ? 'bg-rose-500/10 border-rose-500' : 'bg-rose-50/50 border-rose-500')
                                  : (theme === 'dark' ? 'bg-slate-900/60 border-slate-800 hover:border-slate-700' : 'bg-slate-50 border-slate-200 hover:border-slate-300')
                              }`}
                            >
                              <div className="flex items-center justify-between">
                                <label className="font-bold flex items-center space-x-1">
                                  <span>{spec.label}</span>
                                </label>
                                <span className="font-mono text-[10px] text-sky-400 font-semibold px-1.5 py-0.5 rounded bg-sky-500/10">
                                  {spec.unit}
                                </span>
                              </div>

                              <div className="text-[11px] text-slate-400 flex items-center justify-between gap-2">
                                <span className="truncate">{spec.sublabel}</span>
                                <span className="text-[10px] text-slate-400 font-mono whitespace-nowrap shrink-0">
                                  Range: [{spec.min}–{spec.max}]
                                </span>
                              </div>

                              <div>
                                <input
                                  type="number"
                                  step="any"
                                  value={manualInputs[spec.key]}
                                  onChange={(e) => setManualInputs({ ...manualInputs, [spec.key]: e.target.value })}
                                  placeholder={`e.g. ${spec.placeholder}`}
                                  className={`w-full px-3 py-2 rounded-lg font-mono text-xs outline-none transition ${
                                    isOutOfRange
                                      ? (theme === 'dark'
                                          ? 'bg-slate-950 !border-2 !border-rose-500 ring-2 ring-rose-500/25 text-rose-200 focus:!border-rose-500'
                                          : 'bg-white !border-2 !border-rose-500 ring-2 ring-rose-500/20 text-rose-900 focus:!border-rose-500')
                                      : (theme === 'dark'
                                          ? 'bg-slate-950 border border-slate-700 text-white focus:border-sky-500'
                                          : 'bg-white border border-slate-300 text-slate-900 focus:border-sky-500')
                                  }`}
                                />
                                {isOutOfRange && (
                                  <div className="text-[10px] text-rose-500 font-bold mt-1 flex items-center space-x-1">
                                    <span>⚠ ALERT: Outside range [{spec.min} – {spec.max} {spec.unit}] — NEED MAINTENANCE!</span>
                                  </div>
                                )}
                              </div>

                              <div className="text-[10px] text-slate-400 italic">
                                Hint: {spec.hint}
                              </div>
                            </div>
                          );
                        })}
                      </div>

                      {/* Optional Flight Cycles */}
                      {(() => {
                        const cycVal = manualInputs.cycle;
                        const cycNum = parseFloat(cycVal);
                        const cycOut = cycVal !== '' && !isNaN(cycNum) && (cycNum < 1 || cycNum > 550);
                        const oorSensors = SENSOR_SPECS.filter(s => {
                          const v = parseFloat(manualInputs[s.key]);
                          return manualInputs[s.key] !== '' && !isNaN(v) && (v < s.min || v > s.max);
                        });
                        return (
                          <>
                            <div className={`p-4 rounded-xl border text-xs space-y-2 transition ${
                              cycOut
                                ? (theme === 'dark' ? 'bg-rose-500/10 border-rose-500' : 'bg-rose-50/50 border-rose-500')
                                : (theme === 'dark' ? 'bg-slate-900/60 border-slate-800' : 'bg-slate-50 border-slate-200')
                            }`}>
                              <div className="flex items-center justify-between">
                                <div>
                                  <span className="font-bold text-xs">Engine cycles run so far</span>
                                  <span className="text-slate-400 text-[10px] ml-2">(Optional flight cycle context, range 1–550)</span>
                                </div>
                                <span className="text-[10px] font-mono text-sky-400 px-1.5 py-0.5 rounded bg-sky-500/10">
                                  cycles
                                </span>
                              </div>
                              <input
                                type="number"
                                step="1"
                                value={manualInputs.cycle}
                                onChange={(e) => setManualInputs({ ...manualInputs, cycle: e.target.value })}
                                placeholder="e.g. 120 (leave blank to evaluate sensor readings only)"
                                className={`w-full px-3 py-2 rounded-lg font-mono text-xs outline-none transition ${
                                  cycOut
                                    ? (theme === 'dark'
                                        ? 'bg-slate-950 !border-2 !border-rose-500 ring-2 ring-rose-500/25 text-rose-200 focus:!border-rose-500'
                                        : 'bg-white !border-2 !border-rose-500 ring-2 ring-rose-500/20 text-rose-900 focus:!border-rose-500')
                                    : (theme === 'dark'
                                        ? 'bg-slate-950 border border-slate-700 text-white focus:border-sky-500'
                                        : 'bg-white border border-slate-300 text-slate-900 focus:border-sky-500')
                                }`}
                              />
                              {cycOut && (
                                <div className="text-[10px] text-rose-500 font-bold flex items-center space-x-1">
                                  <span>⚠ ALERT: Outside range [1 – 550 cycles] — NEED MAINTENANCE!</span>
                                </div>
                              )}
                            </div>

                            {(oorSensors.length > 0 || cycOut) && (
                              <div className="p-3 rounded-xl border-2 border-rose-500/70 bg-rose-500/10 text-xs text-rose-400 flex items-start space-x-2">
                                <AlertTriangle className="w-4 h-4 text-rose-500 shrink-0 mt-0.5" />
                                <span>
                                  <strong>Maintenance Alert:</strong> {[...oorSensors.map(s => s.label), ...(cycOut ? ['Flight Cycles'] : [])].join(', ')} outside safe operating limits — <strong>Need Maintenance inspection!</strong>
                                </span>
                              </div>
                            )}
                          </>
                        );
                      })()}

                      {/* Predict Button */}
                      <button
                        type="submit"
                        disabled={manualLoading}
                        className="w-full py-3 rounded-xl font-semibold text-sm bg-gradient-to-r from-sky-500 to-teal-500 text-white shadow-lg shadow-sky-500/20 hover:from-sky-400 hover:to-teal-400 transition flex items-center justify-center space-x-2"
                      >
                        {manualLoading ? (
                          <>
                            <RefreshCw className="w-4 h-4 animate-spin" />
                            <span>Computing Calibrated Failure Risk...</span>
                          </>
                        ) : (
                          <>
                            <Zap className="w-4 h-4" />
                            <span>Predict Failure (Calculate Risk %)</span>
                          </>
                        )}
                      </button>
                    </form>
                  </div>
                </div>

                {/* 2. RESULT UI (5 Cols) */}
                <div className="lg:col-span-5 space-y-6">
                  {manualResult ? (
                    <div className={`aerospace-card-glow p-6 rounded-2xl border border-sky-500/40 space-y-6 ${
                      theme === 'dark' ? 'bg-slate-900/90 text-slate-100' : 'bg-white text-slate-800'
                    }`}>
                      {/* Status Header */}
                      <div className="flex items-center justify-between pb-3 border-b border-slate-700/60">
                        <span className="text-xs uppercase font-mono text-slate-400">Airworthiness Status</span>
                        <span className={`px-2.5 py-1 rounded-full text-xs font-semibold border ${manualResult.badge_class}`}>
                          {manualResult.status} Risk
                        </span>
                      </div>

                      {/* Animated Gauge & Main Percentage Display */}
                      <div className="flex flex-col items-center justify-center text-center py-2">
                        <CircularGauge
                          percent={manualResult.failure_probability_percent}
                          color={manualResult.risk_level_color}
                          theme={theme}
                        />
                        <p className="text-xs text-slate-400 max-w-xs mt-3 leading-relaxed">
                          Estimated chance of engine failure based on the readings you entered.
                        </p>

                        {/* Show on 3D Engine Button */}
                        <button
                          onClick={handleShowOn3D}
                          className="mt-4 px-4 py-2 rounded-xl text-xs font-semibold bg-sky-500/15 text-sky-400 border border-sky-500/30 hover:bg-sky-500/25 transition flex items-center space-x-1.5 shadow"
                        >
                          <Compass className="w-3.5 h-3.5 text-sky-400 animate-spin" />
                          <span>Show on 3D Engine View</span>
                        </button>
                      </div>

                      {/* RUL Estimate (Phase 1 Integration) */}
                      {manualResult.rul_estimate_cycles !== null && (
                        <div className={`p-3.5 rounded-xl border flex items-center justify-between ${
                          theme === 'dark' ? 'bg-slate-950/60 border-slate-800' : 'bg-slate-50 border-slate-200'
                        }`}>
                          <div>
                            <div className="text-xs font-semibold text-slate-400">Phase 1 RUL Estimate</div>
                            <div className="text-xl font-bold font-mono text-sky-400 mt-0.5">
                              {manualResult.rul_estimate_cycles} <span className="text-xs font-normal">cycles</span>
                            </div>
                          </div>
                          <Clock className="w-5 h-5 text-sky-400/70" />
                        </div>
                      )}

                      {/* Out of Range Warnings */}
                      {manualResult.out_of_range_warnings && manualResult.out_of_range_warnings.length > 0 && (
                        <div className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/30 text-amber-400 text-xs space-y-1">
                          <div className="font-bold flex items-center space-x-1">
                            <AlertTriangle className="w-3.5 h-3.5 flex-shrink-0" />
                            <span>Out of Physical Envelope Warning:</span>
                          </div>
                          {manualResult.out_of_range_warnings.map((w, i) => (
                            <p key={i} className="text-[11px] text-amber-300/90 pl-4">• {w}</p>
                          ))}
                        </div>
                      )}

                      {/* Live Google Gemini Aerospace AI Expert Opinion Card */}
                      {manualResult.api_second_opinion && (
                        <div className={`p-4 rounded-xl border space-y-2.5 transition shadow-sm ${
                          theme === 'dark'
                            ? 'bg-gradient-to-br from-indigo-950/40 via-slate-900/60 to-purple-950/30 border-indigo-500/30'
                            : 'bg-gradient-to-br from-indigo-50 via-white to-purple-50 border-indigo-200'
                        }`}>
                          <div className="flex items-center justify-between">
                            <div className="flex items-center space-x-2">
                              <Sparkles className="w-4 h-4 text-indigo-400 animate-pulse" />
                              <span className="font-bold text-xs text-indigo-400">
                                Google Gemini AI Thermodynamic Analysis
                              </span>
                            </div>
                            <span className="text-[10px] font-mono px-2 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 border border-indigo-500/30 font-semibold">
                              {manualResult.api_second_opinion.powered_by || 'Google Gemini'}
                            </span>
                          </div>

                          <p className={`text-xs leading-relaxed ${theme === 'dark' ? 'text-slate-300' : 'text-slate-700'}`}>
                            {manualResult.api_second_opinion.expert_analysis}
                          </p>

                          {manualResult.api_second_opinion.primary_concerns && manualResult.api_second_opinion.primary_concerns.length > 0 && (
                            <div className="space-y-1 pt-1">
                              <span className="text-[10px] font-semibold text-slate-400 uppercase tracking-wider block">
                                Identified Physical Risk Markers:
                              </span>
                              <div className="flex flex-wrap gap-1.5">
                                {manualResult.api_second_opinion.primary_concerns.map((concern, i) => (
                                  <span key={i} className="text-[10px] px-2 py-0.5 rounded bg-rose-500/10 border border-rose-500/20 text-rose-300 font-mono">
                                    {concern}
                                  </span>
                                ))}
                              </div>
                            </div>
                          )}

                          {manualResult.api_second_opinion.action_plan && (
                            <div className="text-[11px] p-2.5 rounded-lg bg-indigo-500/10 border border-indigo-500/20 text-indigo-300 flex items-start space-x-1.5">
                              <span className="font-bold">Directive:</span>
                              <span>{manualResult.api_second_opinion.action_plan}</span>
                            </div>
                          )}

                          <div className="text-[10px] font-mono text-slate-400 flex items-center justify-between pt-1 border-t border-indigo-500/20">
                            <span>Consensus: <strong className="text-sky-400">{manualResult.api_second_opinion.consensus}</strong></span>
                            <span className="text-emerald-400 font-semibold flex items-center space-x-1">
                              <span className="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-ping mr-1"></span>
                              Live API Verified
                            </span>
                          </div>
                        </div>
                      )}

                      {/* SHAP Sensor Contributions Bar Chart */}
                      <div className="space-y-3">
                        <div className={`text-xs font-bold flex items-center justify-between ${
                          theme === 'dark' ? 'text-slate-300' : 'text-slate-700'
                        }`}>
                          <div className="flex items-center space-x-1.5">
                            <BarChart3 className="w-4 h-4 text-sky-400" />
                            <span>Sensor Contributions (SHAP Attributions)</span>
                          </div>
                          <span className="text-[10px] font-mono text-slate-400">IMPACT ON RISK</span>
                        </div>

                        {/* Contribution Bars */}
                        <div className="space-y-2">
                          {manualResult.all_contributions?.map((c, idx) => (
                            <div key={idx} className="space-y-1">
                              <div className="flex items-center justify-between text-[11px]">
                                <span className="font-medium text-slate-300">{c.sensor_name}</span>
                                <span className={`font-mono font-bold ${
                                  c.impact_percent > 0 ? 'text-rose-400' : 'text-emerald-400'
                                }`}>
                                  {c.impact_percent > 0 ? `+${c.impact_percent}%` : `${c.impact_percent}%`}
                                </span>
                              </div>
                              <div className="w-full bg-slate-800 h-1.5 rounded-full overflow-hidden">
                                <div
                                  className={`h-full rounded-full transition-all duration-700 ${
                                    c.impact_percent > 0 ? 'bg-rose-500' : 'bg-emerald-500'
                                  }`}
                                  style={{ width: `${Math.min(100, Math.max(8, Math.abs(c.impact_percent) * 3))}%` }}
                                />
                              </div>
                            </div>
                          ))}
                        </div>

                        {/* Top 3 Contributing Sensor Explanations */}
                        <div className="space-y-2 pt-2">
                          <span className="text-[11px] font-bold text-slate-400 block">Top Contributing Diagnostic Factors:</span>
                          {manualResult.top_contributing_sensors?.map((s, i) => (
                            <div
                              key={i}
                              className={`p-2.5 rounded-xl border text-xs space-y-1 ${
                                theme === 'dark' ? 'bg-slate-950/60 border-slate-800 text-slate-300' : 'bg-slate-50 border-slate-200 text-slate-700'
                              }`}
                            >
                              <div className="flex items-center justify-between font-bold text-sky-400">
                                <span>{s.sensor_name}</span>
                                <span className="font-mono text-rose-400 font-semibold">{s.impact_percent > 0 ? `+${s.impact_percent}% risk` : `${s.impact_percent}% risk`}</span>
                              </div>
                              <p className={theme === 'dark' ? 'text-slate-300' : 'text-slate-600'}>{s.message}</p>
                              <p className="text-[10px] text-slate-400 italic">{s.disclaimer}</p>
                            </div>
                          ))}
                        </div>
                      </div>

                      {/* Your Reading vs Normal Range Mini Charts */}
                      <div className="space-y-3 pt-2 border-t border-slate-700/60">
                        <div className={`text-xs font-bold ${theme === 'dark' ? 'text-slate-300' : 'text-slate-700'}`}>
                          Your Reading vs Normal Range
                        </div>
                        <div className="space-y-2.5">
                          {manualResult.sensor_ranges && Object.entries(manualResult.sensor_ranges).map(([k, r]) => (
                            <div key={k} className={`p-2 rounded-lg border text-xs space-y-1 ${
                              theme === 'dark' ? 'bg-slate-950/40 border-slate-800/80' : 'bg-slate-50 border-slate-200'
                            }`}>
                              <div className="flex items-center justify-between font-mono text-[11px]">
                                <span className="text-slate-400">{r.name}</span>
                                <span className="font-bold text-sky-400">{r.user_value} {r.unit}</span>
                              </div>
                              <div className="relative w-full bg-slate-800 h-2 rounded-full overflow-hidden my-1">
                                <div
                                  className="h-full bg-sky-500 rounded-full transition-all duration-500"
                                  style={{ width: `${Math.min(100, Math.max(5, r.user_percent))}%` }}
                                />
                              </div>
                              <div className="flex items-center justify-between text-[10px] text-slate-400 font-mono">
                                <span>Min: {r.min}</span>
                                <span className="text-emerald-400">Nominal: {r.healthy_mean}</span>
                                <span>Max: {r.max}</span>
                              </div>
                            </div>
                          ))}
                        </div>
                      </div>

                      {/* Prescriptive Recommendation */}
                      <div className={`p-3.5 rounded-xl border text-xs ${
                        theme === 'dark' ? 'bg-slate-900/80 border-slate-800 text-slate-300' : 'bg-slate-50 border-slate-200 text-slate-700'
                      }`}>
                        <span className={`font-bold block mb-1 ${theme === 'dark' ? 'text-white' : 'text-slate-900'}`}>
                          Prescriptive Airworthiness Recommendation:
                        </span>
                        {manualResult.recommendation}
                      </div>

                      {/* Reliability & Honest Disclaimer */}
                      <div className="text-[10px] text-slate-400 font-mono space-y-1 pt-2 border-t border-slate-800/60">
                        <div>Algorithm: {manualResult.model_used}</div>
                        <div>Calibration: {manualResult.reliability_metrics?.calibration} | Test Recall: {manualResult.reliability_metrics?.test_recall} | Brier: {manualResult.reliability_metrics?.brier_score}</div>
                        <div className="italic">* {manualResult.label_disclaimer}</div>
                      </div>
                    </div>
                  ) : (
                    <div className="aerospace-card p-8 rounded-2xl border border-slate-700/60 text-center space-y-3 text-slate-400">
                      <Gauge className="w-10 h-10 mx-auto text-slate-400 opacity-50" />
                      <p className="text-xs">Fill the sensor values on the left and click "Predict Failure" to compute the failure probability gauge.</p>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* TAB CONTENT: ADVANCED BATCH / HISTORY MODE */}
            {failureTabMode === 'batch_history' && (
              <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
                {/* Previous Profile Buttons and Batch File Upload */}
                <div className="lg:col-span-7 space-y-6">
                  <div className="aerospace-card p-6 rounded-2xl border border-slate-700/60 space-y-4">
                    <div className="flex items-center justify-between pb-2 border-b border-slate-700/60">
                      <span className="font-bold text-sm">Select Engine Simulation Profile</span>
                      <span className="text-xs font-mono text-sky-500">1-CLICK EVAL</span>
                    </div>

                    <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
                      <button
                        onClick={() => handleProfileSelect('healthy')}
                        className={`p-3 rounded-xl border text-left transition ${
                          currentProfile === 'healthy' ? 'bg-emerald-500/20 border-emerald-500 text-emerald-400' : 'border-slate-700 hover:bg-slate-800/40 text-slate-400'
                        }`}
                      >
                        <div className="font-bold text-xs">Healthy Flight</div>
                        <div className="text-[10px] text-slate-400 mt-1">Normal cruising profile</div>
                      </button>
                      <button
                        onClick={() => handleProfileSelect('watch')}
                        className={`p-3 rounded-xl border text-left transition ${
                          currentProfile === 'watch' ? 'bg-amber-500/20 border-amber-500 text-amber-400' : 'border-slate-700 hover:bg-slate-800/40 text-slate-400'
                        }`}
                      >
                        <div className="font-bold text-xs">Degradation Watch</div>
                        <div className="text-[10px] text-slate-400 mt-1">Mid-life thermal drift</div>
                      </button>
                      <button
                        onClick={() => handleProfileSelect('critical')}
                        className={`p-3 rounded-xl border text-left transition ${
                          currentProfile === 'critical' ? 'bg-rose-500/20 border-rose-500 text-rose-400' : 'border-slate-700 hover:bg-slate-800/40 text-slate-400'
                        }`}
                      >
                        <div className="font-bold text-xs">Critical Alert</div>
                        <div className="text-[10px] text-slate-400 mt-1">Imminent failure (&lt;30c)</div>
                      </button>
                    </div>

                    {/* Batch Fleet Upload */}
                    <div className="pt-4 border-t border-slate-700/60">
                      <div className="flex items-center justify-between text-xs font-bold mb-2">
                        <span>Batch Fleet Telemetry CSV File</span>
                        <span className="text-slate-400 font-normal">Optional</span>
                      </div>
                      <div className="flex items-center space-x-2">
                        <input
                          type="file"
                          accept=".csv,.txt"
                          id="csvInput"
                          onChange={(e) => setUploadFile(e.target.files[0])}
                          className="hidden"
                        />
                        <label
                          htmlFor="csvInput"
                          className="px-4 py-2 rounded-xl bg-slate-800 text-xs font-semibold text-slate-300 border border-slate-700 hover:bg-slate-700 cursor-pointer"
                        >
                          {uploadFile ? uploadFile.name : 'Select Fleet CSV'}
                        </label>
                        {uploadFile && (
                          <button
                            onClick={handleFileUpload}
                            disabled={uploadLoading}
                            className="px-4 py-2 rounded-xl text-xs font-semibold bg-sky-500 text-white hover:bg-sky-400"
                          >
                            {uploadLoading ? 'Evaluating...' : 'Upload & Triage Fleet'}
                          </button>
                        )}
                      </div>
                    </div>
                  </div>

                  {/* Upload Results Table */}
                  {uploadResult && (
                    <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3">
                      <div className="flex items-center justify-between border-b border-slate-700/60 pb-2">
                        <h4 className="font-bold text-sm">Batch Fleet Evaluation Table</h4>
                        <span className="text-xs font-mono text-slate-400">{uploadResult.total_engines} Engines</span>
                      </div>
                      <div className="overflow-x-auto max-h-60">
                        <table className="w-full text-left text-xs">
                          <thead className="bg-slate-900/60 text-slate-400 font-mono text-[10px]">
                            <tr>
                              <th className="p-2">Unit</th>
                              <th className="p-2">Cycles</th>
                              <th className="p-2">RUL</th>
                              <th className="p-2">Status</th>
                              <th className="p-2">Recommendation</th>
                            </tr>
                          </thead>
                          <tbody className="divide-y divide-slate-800/60 font-mono">
                            {uploadResult.engine_predictions?.map((r, i) => (
                              <tr key={i}>
                                <td className="p-2 font-bold">Engine #{r.engine_id}</td>
                                <td className="p-2">{r.total_cycles_recorded}</td>
                                <td className="p-2 text-sky-400">{r.predicted_rul} cyc</td>
                                <td className="p-2">
                                  <span className={`px-2 py-0.5 rounded-full text-[9px] font-semibold border ${r.badge_class}`}>
                                    {r.health_status}
                                  </span>
                                </td>
                                <td className="p-2 text-slate-400 font-sans">{r.recommendation}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </div>
                  )}
                </div>

                {/* Live Diagnosis Card for Batch Mode */}
                <div className="lg:col-span-5 space-y-6">
                  {failureResult && (
                    <div className={`aerospace-card-glow p-6 rounded-2xl border border-sky-500/40 space-y-6 ${
                      theme === 'dark' ? 'bg-slate-900/90 text-slate-100' : 'bg-white text-slate-800'
                    }`}>
                      <div className="flex items-center justify-between pb-3 border-b border-slate-700/60">
                        <span className="text-xs uppercase font-mono text-slate-400">Flight Status</span>
                        <span className={`px-2.5 py-1 rounded-full text-xs font-semibold border ${failureResult.badge_class}`}>
                          {failureResult.status}
                        </span>
                      </div>

                      <div className="flex flex-col items-center justify-center text-center py-2">
                        <div className={`text-4xl font-extrabold font-mono ${
                          theme === 'dark' ? 'text-white' : 'text-slate-900'
                        }`}>
                          {failureResult.failure_probability}%
                        </div>
                        <span className="text-xs font-mono text-slate-400 uppercase mt-1">
                          Failure Probability within 30 Cycles
                        </span>
                      </div>

                      <div className="space-y-2">
                        <div className={`text-xs font-bold ${theme === 'dark' ? 'text-slate-300' : 'text-slate-700'}`}>
                          Contributing Factors:
                        </div>
                        {failureResult.contributing_factors?.map((f, i) => (
                          <div key={i} className={`p-3 rounded-xl border text-xs space-y-1 ${
                            theme === 'dark' ? 'bg-slate-900/60 border-slate-800 text-slate-300' : 'bg-slate-50 border-slate-200 text-slate-700'
                          }`}>
                            <div className="flex items-center justify-between font-bold text-sky-400">
                              <span>{f.sensor_group} ({f.sensor})</span>
                              <span className="text-slate-400 font-mono">{f.current_value}</span>
                            </div>
                            <p className={theme === 'dark' ? 'text-slate-300' : 'text-slate-600'}>{f.likely_cause}</p>
                          </div>
                        ))}
                      </div>

                      <div className={`p-3.5 rounded-xl border text-xs ${
                        theme === 'dark' ? 'bg-slate-900/80 border-slate-800 text-slate-300' : 'bg-slate-50 border-slate-200 text-slate-700'
                      }`}>
                        <span className={`font-bold block mb-1 ${theme === 'dark' ? 'text-white' : 'text-slate-900'}`}>
                          Recommendation:
                        </span>
                        {failureResult.recommendation}
                      </div>
                    </div>
                  )}
                </div>
              </div>
            )}
          </div>
        )}

        {/* ================= VIEW 5: MODEL RESULTS ================= */}
        {activeTab === 'results' && (
          <div className="space-y-8 animate-fadeIn">
            <div className="pb-4 border-b border-slate-700/60">
              <h1 className="text-2xl sm:text-3xl font-extrabold">Complete Model Benchmarks & Metrics</h1>
              <p className="text-xs sm:text-sm text-slate-400">
                Phase 1 RUL Regression & Phase 2 Failure Classification evaluated on holdout test engines.
              </p>
            </div>

            {/* Top Scorecards */}
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60">
                <div className="text-xs text-slate-400">RUL Regression RMSE</div>
                <div className="text-2xl font-bold font-mono text-sky-400 mt-1">
                  {metrics?.comparison ? metrics.comparison[metrics.best_model]?.test_rmse : '11.571'}
                </div>
                <div className="text-[10px] text-slate-400 font-mono">Cycles (HistGradientBoosting)</div>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60">
                <div className="text-xs text-slate-400">Failure Recall (Critical)</div>
                <div className="text-2xl font-bold font-mono text-teal-400 mt-1">
                  {failureMetrics?.champion_metrics?.recall ? `${(failureMetrics.champion_metrics.recall * 100).toFixed(1)}%` : '95.3%'}
                </div>
                <div className="text-[10px] text-slate-400 font-mono">Missed failure rate &lt; 5%</div>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60">
                <div className="text-xs text-slate-400">Failure ROC-AUC</div>
                <div className="text-2xl font-bold font-mono text-amber-400 mt-1">
                  {failureMetrics?.champion_metrics?.roc_auc || '0.9936'}
                </div>
                <div className="text-[10px] text-slate-400 font-mono">Discriminative fidelity</div>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60">
                <div className="text-xs text-slate-400">Advance Warning Time</div>
                <div className="text-2xl font-bold font-mono text-rose-400 mt-1">
                  {failureMetrics?.champion_metrics?.avg_warning_cycles || '41.7'} cyc
                </div>
                <div className="text-[10px] text-slate-400 font-mono">Prior to failure threshold</div>
              </div>
            </div>

            {/* Failure Classifier Benchmark Table */}
            <div className="aerospace-card rounded-2xl border border-slate-700/60 overflow-hidden">
              <div className="p-4 border-b border-slate-700/60 flex items-center justify-between">
                <div>
                  <h3 className="font-bold text-base">Phase 2 Supervised Failure Classifiers</h3>
                  <p className="text-xs text-slate-400">Evaluated on 15 untouched test engines (3,410 cycles) with SMOTE training.</p>
                </div>
                <span className="text-xs font-mono text-teal-400">RECALL PRIORITIZED</span>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-xs">
                  <thead className="bg-slate-900/60 text-slate-400 font-mono uppercase text-[10px]">
                    <tr>
                      <th className="px-4 py-3">Classifier</th>
                      <th className="px-4 py-3 text-center">Accuracy</th>
                      <th className="px-4 py-3 text-center">Recall (Critical)</th>
                      <th className="px-4 py-3 text-center">Precision</th>
                      <th className="px-4 py-3 text-center">F1-Score</th>
                      <th className="px-4 py-3 text-center">ROC-AUC</th>
                      <th className="px-4 py-3 text-center">False Alarm Rate</th>
                      <th className="px-4 py-3 text-center">Avg Warning Lead</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/60 font-mono">
                    {failureMetrics?.comparison && Object.entries(failureMetrics.comparison).map(([mName, val], idx) => (
                      <tr key={idx} className={mName === failureMetrics.champion_model ? 'bg-sky-500/10' : ''}>
                        <td className={`px-4 py-3 font-bold font-sans ${
                          theme === 'dark' ? 'text-white' : 'text-slate-900'
                        }`}>
                          {mName}
                          {mName === failureMetrics.champion_model && (
                            <span className="ml-2 px-1.5 py-0.5 rounded text-[9px] bg-teal-500/20 text-teal-300 border border-teal-500/30">
                              CHAMPION
                            </span>
                          )}
                        </td>
                        <td className="px-4 py-3 text-center">{(val.accuracy * 100).toFixed(1)}%</td>
                        <td className="px-4 py-3 text-center font-bold text-teal-400">{(val.recall * 100).toFixed(1)}%</td>
                        <td className="px-4 py-3 text-center">{(val.precision * 100).toFixed(1)}%</td>
                        <td className="px-4 py-3 text-center">{val.f1}</td>
                        <td className="px-4 py-3 text-center text-sky-400">{val.roc_auc}</td>
                        <td className="px-4 py-3 text-center text-slate-400">{(val.false_alarm_rate * 100).toFixed(1)}%</td>
                        <td className="px-4 py-3 text-center font-bold text-amber-400">{val.avg_warning_cycles} cyc</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            {/* Embedded Analytical Charts Grid */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3">
                <h4 className="font-bold text-sm">Failure Prediction Confusion Matrix</h4>
                <div className="rounded-xl overflow-hidden bg-slate-950/60 p-2 flex items-center justify-center">
                  <img
                    src={`${API_BASE}/reports/charts/failure_confusion_matrix.png`}
                    alt="Confusion Matrix"
                    className="max-h-72 w-auto object-contain rounded"
                    onError={(e) => { e.target.style.display = 'none'; }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  95.3% of true critical failures are caught in advance, with minimal missed alarms.
                </p>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3">
                <h4 className="font-bold text-sm">ROC and Precision-Recall Curves</h4>
                <div className="rounded-xl overflow-hidden bg-slate-950/60 p-2 flex items-center justify-center">
                  <img
                    src={`${API_BASE}/reports/charts/failure_roc_pr_curve.png`}
                    alt="ROC & PR Curves"
                    className="max-h-72 w-auto object-contain rounded"
                    onError={(e) => { e.target.style.display = 'none'; }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  High area under the curve (ROC-AUC &gt; 0.99) demonstrates separation between safe and impending failure cycles.
                </p>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3">
                <h4 className="font-bold text-sm">Predicted vs Actual RUL Parity (Phase 1)</h4>
                <div className="rounded-xl overflow-hidden bg-slate-950/60 p-2 flex items-center justify-center">
                  <img
                    src={`${API_BASE}/reports/charts/predicted_vs_actual.png`}
                    alt="RUL Scatter"
                    className="max-h-72 w-auto object-contain rounded"
                    onError={(e) => { e.target.style.display = 'none'; }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  11.57 cycles test RMSE with 110-cycle piecewise linear plateau.
                </p>
              </div>

              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3">
                <h4 className="font-bold text-sm">Top Failure Predictive Features</h4>
                <div className="rounded-xl overflow-hidden bg-slate-950/60 p-2 flex items-center justify-center">
                  <img
                    src={`${API_BASE}/reports/charts/failure_feature_importance.png`}
                    alt="Feature Importance"
                    className="max-h-72 w-auto object-contain rounded"
                    onError={(e) => { e.target.style.display = 'none'; }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  Exhaust temperature (T50) and static pressure (Ps30) contribute highest diagnostic importance.
                </p>
              </div>

              {/* Single-Reading Failure Model Calibration Curve Chart */}
              <div className="aerospace-card p-5 rounded-2xl border border-slate-700/60 space-y-3 lg:col-span-2">
                <div className="flex items-center justify-between">
                  <h4 className="font-bold text-sm">Single-Reading Model Probability Calibration Curve (Platt Scaled)</h4>
                  <span className="text-xs font-mono text-sky-400">BRIER SCORE: 0.0244</span>
                </div>
                <div className="rounded-xl overflow-hidden bg-slate-950/60 p-2 flex items-center justify-center">
                  <img
                    src={`${API_BASE}/reports/charts/failure_single_calibration_curve.png`}
                    alt="Calibration Curve"
                    className="max-h-80 w-auto object-contain rounded"
                    onError={(e) => { e.target.style.display = 'none'; }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  Sigmoidal Platt calibration on holdout engines ensures predicted failure percentages closely mirror true real-world failure frequencies (a 70% prediction corresponds to ~70% empirical failure likelihood).
                </p>
              </div>
            </div>

            {/* RUL 2 Quick vs Full Single-Reading Benchmark Table */}
            {rul2Metrics && (
              <div className="aerospace-card rounded-2xl border border-slate-700/60 overflow-hidden">
                <div className="p-4 border-b border-slate-700/60 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                  <div>
                    <h3 className="font-bold text-base">Phase 1 Update (RUL 2): Single-Reading Key Parameters (Quick vs Full)</h3>
                    <p className="text-xs text-slate-400">
                      Evaluated on the same 15 untouched FD003 test engines (3,410 cycles) with piecewise linear cap = {rul2Metrics.full?.selected_rul_cap || 125}.
                    </p>
                  </div>
                  <span className="text-xs font-mono text-sky-400">NO ROLLING HISTORY</span>
                </div>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4 p-4">
                  {['full', 'quick'].map((mKey) => {
                    const block = rul2Metrics[mKey];
                    if (!block) return null;
                    return (
                      <div key={mKey} className={`p-4 rounded-xl border space-y-3 ${
                        theme === 'dark' ? 'bg-slate-950/60 border-slate-800' : 'bg-slate-50 border-slate-200'
                      }`}>
                        <div className="flex items-center justify-between">
                          <span className="font-bold text-sm uppercase">
                            {mKey === 'full' ? `Full Mode (${block.features_count} Features)` : `Quick Mode (${block.features_count} Features)`}
                          </span>
                          <span className="text-[10px] font-mono px-2 py-0.5 rounded bg-teal-500/15 text-teal-400 border border-teal-500/30">
                            Best Val: {block.champion_model}
                          </span>
                        </div>
                        <table className="w-full text-left text-[11px] font-mono">
                          <thead className="text-slate-400 border-b border-slate-700/50">
                            <tr>
                              <th className="py-1.5">Model</th>
                              <th className="py-1.5 text-right">Test RMSE</th>
                              <th className="py-1.5 text-right">MAE</th>
                              <th className="py-1.5 text-right">R²</th>
                              <th className="py-1.5 text-right">NASA</th>
                            </tr>
                          </thead>
                          <tbody className="divide-y divide-slate-800/50">
                            {Object.entries(block.comparison || {}).map(([name, st]) => (
                              <tr key={name} className={name === block.champion_model ? 'text-sky-400 font-bold' : ''}>
                                <td className="py-1.5 font-sans">{name}</td>
                                <td className="py-1.5 text-right">{st.test_rmse}</td>
                                <td className="py-1.5 text-right">{st.test_mae}</td>
                                <td className="py-1.5 text-right">{st.test_r2}</td>
                                <td className="py-1.5 text-right">{st.test_nasa}</td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                        <p className="text-[11px] text-slate-400">
                          {block.comparison_vs_phase1?.summary}
                        </p>
                      </div>
                    );
                  })}
                </div>
              </div>
            )}
          </div>
        )}

        {/* ================= VIEW 6: ABOUT ================= */}
        {activeTab === 'about' && (
          <div className="space-y-8 animate-fadeIn max-w-4xl mx-auto">
            <div className="pb-4 border-b border-slate-700/60">
              <h1 className="text-2xl sm:text-3xl font-extrabold">About JetGuard Engine Health Monitoring</h1>
              <p className="text-xs sm:text-sm text-slate-400">
                Phase 1 & Phase 2 System Architecture, Sensor Mapping, and Research Methodology.
              </p>
            </div>

            <div className="aerospace-card p-6 rounded-2xl border border-slate-700/60 space-y-4">
              <h3 className="font-bold text-base flex items-center space-x-2 text-sky-400">
                <Sparkles className="w-5 h-5" />
                <span>Phase 2 Advancements</span>
              </h3>
              <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                Phase 2 extends JetGuard from numerical Remaining Useful Life prediction to full-scale 
                <strong> Engine Health Monitoring (EHM)</strong>. It integrates dynamic dataset-driven sensor mapping 
                across 8 diagnostic target groups, procedural 3D turbofan visualization with interactive sensor hotspots, 
                high-recall failure classification, plain-language diagnostic cause explanations, and dark/light mode themes.
              </p>
            </div>

            <div className="aerospace-card p-6 rounded-2xl border border-slate-700/60 space-y-4">
              <h3 className="font-bold text-base flex items-center space-x-2 text-teal-400">
                <Database className="w-5 h-5" />
                <span>Sensor Mapping & Honesty Policy</span>
              </h3>
              <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
                JetGuard prioritizes high-utility physical telemetry from the NASA C-MAPSS FD003 benchmark fleet. 
                Instead of unpopulated placeholder channels, failure prediction leverages the 8 highest-correlation, 
                physically informative sensor channels: LPC/HPC Temperatures (T24, T30), Exhaust Gas Temperature (T50), 
                HPC Total & Static Pressures (P30, Ps30), Core Spool Speed (Nc), Fuel Flow Ratio (phi), and Bleed Enthalpy (htBleed). 
                All 8 telemetry inputs are fully active, calibrated, and explainable via real-time SHAP feature attribution.
              </p>
            </div>
          </div>
        )}

      </main>

      {/* Aerospace Footer */}
      <footer className={`border-t py-6 mt-12 text-xs transition-colors duration-200 ${
        theme === 'dark' ? 'border-slate-800 bg-[#0a0f1d] text-slate-400' : 'border-slate-200 bg-white text-slate-500'
      }`}>
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center space-x-2">
            <span className="font-bold">JetGuard System</span>
            <span>•</span>
            <span>Phase 1 (RUL) & Phase 2 (Failure Diagnostics + 3D EHM)</span>
          </div>
          <div className="text-[11px] font-mono">
            NASA C-MAPSS FD003 Benchmark Fleet • Strict Zero Leakage
          </div>
          <div>
            © 2026 Aerospace Prognostics Lab. All models verified.
          </div>
        </div>
      </footer>
    </div>
  );
}
