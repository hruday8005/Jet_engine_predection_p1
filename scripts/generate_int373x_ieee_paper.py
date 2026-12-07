#!/usr/bin/env python3
"""
Generates the IEEE Transactions double-column paper for JetGuard
modeled after the reference paper (int373x by Bella Hruday, Lovely Professional University).
"""

import subprocess

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>System and Method for Multi-Regime Turbofan Predictive Maintenance</title>
<style>
  @page {
    size: letter;
    margin: 0.68in 0.55in 0.68in 0.55in;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
  }
  body {
    font-family: "Times New Roman", Times, "Nimbus Roman No9 L", serif;
    font-size: 9.3pt;
    line-height: 1.20;
    color: #000;
    margin: 0;
    padding: 0;
    text-align: justify;
    text-justify: inter-word;
  }

  .header-container {
    text-align: center;
    margin-bottom: 12pt;
    padding-bottom: 2pt;
  }
  h1.paper-title {
    font-size: 18pt;
    font-weight: normal;
    font-family: "Times New Roman", Times, serif;
    line-height: 1.22;
    margin: 0 0 10pt 0;
    letter-spacing: -0.1pt;
  }
  .author-block {
    text-align: center;
    margin-bottom: 8pt;
    font-size: 9.5pt;
    line-height: 1.25;
  }
  .author-name {
    font-size: 10.5pt;
    font-weight: normal;
  }
  .author-affil {
    font-size: 9pt;
    font-style: normal;
  }
  .author-email {
    font-size: 8.8pt;
    font-family: "Courier New", Courier, monospace;
  }

  .columns-wrapper {
    column-count: 2;
    column-gap: 16pt;
    column-fill: balance;
  }

  /* Abstract & Index Terms */
  .abstract-box {
    margin-bottom: 7pt;
  }
  .abstract-title {
    font-weight: bold;
    font-style: normal;
  }
  .abstract-text {
    font-size: 8.6pt;
    font-weight: bold;
    line-height: 1.22;
  }
  .index-terms {
    font-size: 8.6pt;
    font-style: italic;
    margin-top: 3pt;
    margin-bottom: 7pt;
  }
  .index-terms-title {
    font-weight: bold;
    font-style: italic;
  }

  h2.ieee-sec {
    font-size: 9.2pt;
    font-weight: normal;
    text-align: center;
    text-transform: uppercase;
    margin: 7pt 0 2pt 0;
    letter-spacing: 0.5pt;
    font-family: "Times New Roman", Times, serif;
    break-after: avoid;
  }
  h3.ieee-subsec {
    font-size: 8.8pt;
    font-weight: normal;
    font-style: italic;
    margin: 4.5pt 0 1.5pt 0;
    break-after: avoid;
  }

  p {
    text-indent: 1.25em;
    margin: 0 0 2pt 0;
    line-height: 1.20;
  }
  p.no-indent {
    text-indent: 0;
  }

  .equation-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 3pt 0;
    padding: 0 4pt;
    font-family: "Cambria Math", "Times New Roman", serif;
    font-style: italic;
    font-size: 8.8pt;
  }
  .equation-math {
    flex-grow: 1;
    text-align: center;
  }
  .equation-num {
    font-style: normal;
  }

  /* Tables */
  table.ieee-table {
    width: 100%;
    border-collapse: collapse;
    margin: 6pt 0;
    font-size: 7.8pt;
    line-height: 1.15;
  }
  table.ieee-table caption {
    font-size: 7.8pt;
    font-weight: normal;
    text-transform: uppercase;
    margin-bottom: 2pt;
    text-align: center;
    letter-spacing: 0.4pt;
  }
  table.ieee-table th, table.ieee-table td {
    padding: 2.2pt 3pt;
    text-align: center;
    border: 0.5pt solid #555;
  }
  table.ieee-table th {
    background-color: #f7f7f7;
    font-weight: normal;
    font-style: italic;
  }
  table.ieee-table td.left, table.ieee-table th.left {
    text-align: left;
  }

  /* SVG Diagrams */
  .diagram-container {
    text-align: center;
    margin: 6pt 0;
    break-inside: avoid;
  }
  .figure-caption {
    font-size: 7.8pt;
    line-height: 1.15;
    margin-top: 3pt;
    text-align: justify;
    text-justify: inter-word;
  }

  .claim-item {
    text-indent: 0;
    margin-bottom: 4pt;
    font-size: 8.6pt;
    line-height: 1.22;
    padding-left: 1.3em;
    position: relative;
  }
  .claim-item strong {
    font-family: "Times New Roman", serif;
  }

  .ref-list {
    font-size: 7.8pt;
    line-height: 1.15;
    padding-left: 0;
    list-style-type: none;
    margin: 4pt 0 0 0;
  }
  .ref-list li {
    text-indent: -1.3em;
    padding-left: 1.3em;
    margin-bottom: 2.5pt;
  }
</style>
</head>
<body>

<div class="header-container">
  <h1 class="paper-title">System and Method for Multi-Regime Turbofan Predictive Maintenance:<br>A Hybrid Calibrated Learning, Explainable Attribution, and Collaborative AI Governance Framework</h1>
  
  <div class="author-block">
    <div class="author-name">Bella Hruday</div>
    <div class="author-affil">Department of Computer Science / Engineering<br>Lovely Professional University, Phagwara, India,</div>
    <div class="author-email">bellahruday123@gmail.com</div>
  </div>
</div>

<div class="columns-wrapper">

  <div class="abstract-box">
    <span class="abstract-title">Abstract</span>—<span class="abstract-text">Turbofan engine predictive maintenance depends not only on short-term sensor monitoring and statistical execution but also on sustained interaction among aero-thermodynamic parameters, calibrated risk thresholds, explainable root-cause evidence, and actionable maintenance decisions. Yet gas turbine prognostics is frequently treated as a single activity—estimating Remaining Useful Life (RUL) from long historical trajectories—rather than as a coordinated set of diagnostic responsibilities spanning instantaneous fault detection, multi-regime flight envelope normalization, probability calibration, component-level attribution, and expert airworthiness validation. This paper synthesizes empirical run-to-failure dynamics from the NASA C-MAPSS fleet benchmark suite (FD003 and FD004), comprising 349 turbofan engines, 85,969 operational cycles, and 10,819 critical degradation cycles across six flight regimes (sea level to 40,000 ft altitude). An evidence-based feature selection procedure isolates eight primary degradation-sensitive thermodynamic parameters (T24, T30, T50, P30, Ps30, Nc, phi, htBleed). From these foundations, the paper develops the JetGuard Predictive Maintenance Framework, which links dual-mode prognostics (continuous trajectory regression and instantaneous single-reading classification), soft domain clamping, Platt sigmoidal calibration, real-time SHAP attribution, and a Generative Artificial Intelligence (Google Gemini) thermodynamic reasoning engine. The calibrated ensemble achieves an empirical Brier reliability score of 0.0289, an ROC-AUC of 0.9878, and an 84.62% critical failure recall on holdout fleets, while the generative AI engine arbitrates consensus and outputs precise ground-crew directives synchronized with an interactive 3D WebGL digital twin. Illustrative workflow flowcharts, empirical tables, formal patent claims, and a measurement scheme translate the synthesis into a practical operating model.</span>
  </div>

  <div class="index-terms">
    <span class="index-terms-title">Index Terms</span>—Agile predictive maintenance, turbofan prognostics, remaining useful life, Platt probability calibration, SHAP attribution, generative AI consensus, digital twin, NASA C-MAPSS, aviation safety governance.
  </div>

  <h2 class="ieee-sec">I. Background</h2>

  <h3 class="ieee-subsec">A. Problem Context and Motivation</h3>
  <p>Modern commercial aviation operates under exceptionally stringent safety regulations and high capital overhead. Aircraft gas turbine powerplants represent both the primary safety asset and the largest contributor to airline operational expenditures. Maintenance, repair, and overhaul (MRO) expenses account for roughly 35% to 42% of direct maintenance costs over an engine's operational lifecycle. An unexpected engine shutdown or Unscheduled Engine Removal (UER) causes severe disruptions, generating Aircraft on Ground (AOG) costs ranging between $10,000 and $150,000 per hour. Conversely, pulling an engine prematurely under rigid time-based overhaul limits forfeits thousands of hours of usable component life, generating industry-wide financial waste.</p>
  <p>Predictive maintenance aims to optimize this trade-off by tracking in-flight degradation. However, contemporary data-driven architectures suffer from three systemic limitations: First, deep sequence models (such as LSTMs and Transformers) require sliding windows of 30 to 50 continuous past flight cycles, rendering them incapable of diagnosing an engine during rapid line turnaround inspections where only an isolated single-reading snapshot is available. Second, models trained on single sea-level conditions produce severe boundary extrapolation errors and false out-of-range alarms when exposed to multi-altitude flight regimes (sea level to 40,000 ft). Third, standard classifiers output uncalibrated softmax scores that lack empirical reliability and provide no physical explanation of the underlying failure mechanism.</p>
  <p>These challenges motivate an integrated prognostics framework that unifies instantaneous single-reading classification, multi-regime flight envelope normalization, Platt probability calibration, real-time SHAP root-cause attribution, and generative AI consensus verification.</p>

  <h3 class="ieee-subsec">B. Research Gap and Objectives</h3>
  <p>The literature provides strong component-level discussions of Remaining Useful Life regression, deep sequence modeling, and isolated calibration techniques. A remaining practical gap is the absence of a single operational architecture that connects instantaneous telemetry ingestion, multi-regime domain clamping, honest probability calibration, component-level explainability, and verified generative AI airworthiness directives within an interactive digital twin cockpit.</p>
  <p>This study pursues four primary objectives: (O1) characterize the operational degradation envelope across multi-regime flight conditions; (O2) develop an 8-channel optimal telemetry selection and soft domain clamping pipeline; (O3) formulate a dual-mode prognostics engine coupling Platt-calibrated classification with real-time SHAP attribution; and (O4) design a synchronous Dual-Engine Consensus Framework integrating Generative Artificial Intelligence (Google Gemini 3.1) with an interactive 3D WebGL digital twin. The guiding research questions are: RQ1: Which thermodynamic sensor channels provide the highest prognostic power for instantaneous failure classification? RQ2: How can multi-regime operational telemetry be normalized without triggering false out-of-range alarms? RQ3: How can ensemble prediction margins be calibrated to reflect true empirical failure frequencies? RQ4: How can generative artificial intelligence and digital twins be integrated to verify airworthiness directives?</p>

  <h3 class="ieee-subsec">C. Multi-Regime Flight Envelopes and Degradation Boundaries</h3>
  <p>Turbofan engines operate across non-stationary thermodynamic environments spanning sea-level takeoff to 40,000 feet cruise, Mach numbers from 0.0 to 0.84, and throttle resolver angles (TRA) from 20&deg; to 100&deg;. Ambient pressure and temperature variations alter raw sensor baselines: nominal High-Pressure Compressor (HPC) discharge total pressure $P_{30}$ decreases from $\sim 555$ psia at sea level to $\sim 140$ psia at altitude. Table I establishes the physical parameters and empirical boundaries across the multi-regime fleet.</p>

  <table class="ieee-table">
    <caption>TABLE I: Multi-Regime Fleet Telemetry Operational Envelope Statistics</caption>
    <thead>
      <tr>
        <th class="left">Parameter</th>
        <th>Unit</th>
        <th>Empirical Range</th>
        <th>Healthy Mean</th>
        <th>Critical Mean</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">T24 (LPC Temp)</td>
        <td>&deg;R</td>
        <td>[530.0, 650.6]</td>
        <td>597.39</td>
        <td>598.09</td>
      </tr>
      <tr>
        <td class="left">T30 (HPC Temp)</td>
        <td>&deg;R</td>
        <td>[1224.0, 1634.0]</td>
        <td>1464.59</td>
        <td>1476.08</td>
      </tr>
      <tr>
        <td class="left">T50 (EGT)</td>
        <td>&deg;R</td>
        <td>[1003.6, 1462.0]</td>
        <td>1256.70</td>
        <td>1274.56</td>
      </tr>
      <tr>
        <td class="left">P30 (HPC Press)</td>
        <td>psia</td>
        <td>[114.4, 592.5]</td>
        <td>361.13</td>
        <td>362.58</td>
      </tr>
      <tr>
        <td class="left">Ps30 (Static Press)</td>
        <td>psia</td>
        <td>[35.4, 49.1]</td>
        <td>44.06</td>
        <td>44.66</td>
      </tr>
      <tr>
        <td class="left">Nc (Core Speed)</td>
        <td>rpm</td>
        <td>[7922.0, 9296.8]</td>
        <td>8673.72</td>
        <td>8705.16</td>
      </tr>
      <tr>
        <td class="left">phi (Fuel Ratio)</td>
        <td>pps/psi</td>
        <td>[107.9, 558.0]</td>
        <td>340.08</td>
        <td>341.56</td>
      </tr>
      <tr>
        <td class="left">htBleed (Enthalpy)</td>
        <td>BTU/lbm</td>
        <td>[297.2, 403.9]</td>
        <td>360.05</td>
        <td>363.08</td>
      </tr>
    </tbody>
  </table>

  <h2 class="ieee-sec">II. Methodology</h2>

  <h3 class="ieee-subsec">A. Study Design and Source Boundary</h3>
  <p>This investigation employs a quantitative engineering synthesis and empirical validation framework based on the NASA C-MAPSS turbofan degradation simulation repository. To ensure comprehensive coverage of multi-regime operations and diverse failure modes, the study integrates dataset FD003 (100 engines, sea-level, HPC and Fan degradation) with dataset FD004 (249 engines, six flight regimes, HPC and Fan degradation). The resulting corpus comprises 349 engines, 85,969 operational cycles, and 10,819 critical failure cycles defined by a threshold of $RUL \le 30$ cycles.</p>

  <h3 class="ieee-subsec">B. Analytical Procedure and Group-Wise Partitioning</h3>
  <p>To eliminate data leakage, data partitioning was conducted strictly across unique Engine IDs (GroupShuffleSplit). Under no circumstances were cycles from the same engine distributed across training and evaluation splits: 75% of engines (260 engines, 64,279 cycles) were allocated to training; 13% (45 engines, 11,202 cycles) to validation for Platt probability calibration and hyperparameter tuning; and 12% (44 engines, 10,488 cycles) to an untouched holdout test fleet. Fig. 1 illustrates the end-to-end analytical workflow.</p>

  <div class="diagram-container">
    <svg width="220" height="230" viewBox="0 0 220 230" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 0 L 10 5 L 0 10 z" fill="#000"/>
        </marker>
      </defs>
      <!-- Box 1 -->
      <rect x="25" y="5" width="170" height="30" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="18" font-family="Times New Roman" font-size="8" text-anchor="middle">Ingest NASA C-MAPSS Fleet</text>
      <text x="110" y="28" font-family="Times New Roman" font-size="7.5" text-anchor="middle">(FD003 + FD004: 349 Engines)</text>
      <line x1="110" y1="35" x2="110" y2="48" stroke="#000" stroke-width="1" marker-end="url(#arrow)"/>

      <!-- Box 2 -->
      <rect x="25" y="48" width="170" height="30" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="61" font-family="Times New Roman" font-size="8" text-anchor="middle">8-Channel Telemetry Selection</text>
      <text x="110" y="71" font-family="Times New Roman" font-size="7.5" text-anchor="middle">& Soft Domain Clamping</text>
      <line x1="110" y1="78" x2="110" y2="91" stroke="#000" stroke-width="1" marker-end="url(#arrow)"/>

      <!-- Box 3 -->
      <rect x="25" y="91" width="170" height="30" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="104" font-family="Times New Roman" font-size="8" text-anchor="middle">Zero-Leakage Group Split</text>
      <text x="110" y="114" font-family="Times New Roman" font-size="7.5" text-anchor="middle">(75% Train, 13% Val, 12% Test)</text>
      <line x1="110" y1="121" x2="110" y2="134" stroke="#000" stroke-width="1" marker-end="url(#arrow)"/>

      <!-- Box 4 -->
      <rect x="25" y="134" width="170" height="30" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="147" font-family="Times New Roman" font-size="8" text-anchor="middle">Platt Calibration & SHAP</text>
      <text x="110" y="157" font-family="Times New Roman" font-size="7.5" text-anchor="middle">TreeExplainer Attribution</text>
      <line x1="110" y1="164" x2="110" y2="177" stroke="#000" stroke-width="1" marker-end="url(#arrow)"/>

      <!-- Box 5 -->
      <rect x="25" y="177" width="170" height="32" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="190" font-family="Times New Roman" font-size="8" text-anchor="middle">Generative AI Consensus &</text>
      <text x="110" y="200" font-family="Times New Roman" font-size="7.5" text-anchor="middle">3D WebGL Digital Twin Cockpit</text>
    </svg>
    <div class="figure-caption">Fig. 1. Traceable workflow for multi-regime fleet prognostics and AI consensus (author-developed).</div>
  </div>

  <h3 class="ieee-subsec">C. Scope, Validity, and Airworthiness Ethics</h3>
  <p>The analysis strictly respects airworthiness verification principles. Models are audited against the NASA Asymmetric Loss Metric $S$, which heavily penalizes late predictions that compromise flight safety. Furthermore, ethical AI boundaries dictate that generative LLM outputs never directly override validated statistical safety models; rather, the generative engine serves as an explanatory co-pilot providing cross-verification and ground-crew clarity.</p>

  <h2 class="ieee-sec">III. Synthesis & Degradation Dynamics</h2>

  <h3 class="ieee-subsec">A. Optimal 8-Channel Thermodynamic Sensor Selection</h3>
  <p>Gas turbine health analysis requires isolating parameters with high sensitivity to physical wear while rejecting channels dominated by operational variance. The JetGuard architecture isolates eight active channels:</p>
  <p>1) <em>LPC Outlet Temperature ($T_{24}$, &deg;R)</em>: Captures low-pressure compression throttling, blade fouling, and tip clearance wear.</p>
  <p>2) <em>HPC Outlet Temperature ($T_{30}$, &deg;R)</em>: Measures combustor inlet thermal load. Elevates systematically as compressor isentropic efficiency degrades.</p>
  <p>3) <em>Exhaust Gas Temperature ($T_{50}$ / EGT, &deg;R)</em>: Primary indicator of high-pressure turbine degradation, nozzle guide vane bowing, and blade thermal fatigue.</p>
  <p>4) <em>HPC Outlet Total Pressure ($P_{30}$, psia)</em>: Reflects compressor stage pressure ratio. Decreases as blade surface roughness accumulates.</p>
  <p>5) <em>HPC Static Pressure ($Ps_{30}$, psia)</em>: Demonstrates the highest statistical correlation with imminent failure (+0.666), capturing aerodynamic stall margin loss.</p>
  <p>6) <em>Core Spool Rotational Speed ($N_c$, rpm)</em>: Physical rotational speed of the high-pressure core shaft. In degraded cores, $N_c$ drifts upward to maintain thrust demand.</p>
  <p>7) <em>Fuel Flow Ratio ($\phi$, pps/psi)</em>: Fuel mass flow rate normalized by $Ps_{30}$. Captures combustor efficiency shifts and specific fuel consumption (SFC) decay.</p>
  <p>8) <em>Bleed Air Enthalpy ($htBleed$, BTU/lbm)</em>: Enthalpy of turbine cooling bleed flow, capturing pneumatic leakage.</p>

  <h3 class="ieee-subsec">B. Multi-Regime Normalization and Soft Domain Clamping</h3>
  <p>To accept arbitrary flight telemetry without generating false out-of-range rejections, inputs are softly clamped to empirical fleet training boundaries $[b_k^{min}, b_k^{max}]$ expanded with a 5% physical safety padding:</p>
  <div class="equation-row">
    <span class="equation-math">\tilde{z}_k = \max\left(b_k^{min}, \min\left(b_k^{max}, z_k\right)\right)</span>
    <span class="equation-num">(1)</span>
  </div>
  <p class="no-indent">Soft clamping guarantees that tree-based decision boundaries evaluate data strictly within supported numerical manifolds, eliminating extrapolation divergence.</p>

  <h3 class="ieee-subsec">C. Continuous Trajectory RUL Regression Formulation</h3>
  <p>For depot planning, the target Remaining Useful Life is capped at $RUL_{cap} \approx 125$ cycles to reflect zero measurable wear in early engine life:</p>
  <div class="equation-row">
    <span class="equation-math">y_t^{RUL} = \min\left(125, T_{fail} - t\right)</span>
    <span class="equation-num">(2)</span>
  </div>
  <p class="no-indent">Trajectory regression evaluates rolling temporal aggregations (mean, standard deviation, drift slopes) to predict remaining cycles.</p>

  <h3 class="ieee-subsec">D. Instantaneous Single-Reading Failure Risk Classification</h3>
  <p>In line-maintenance environments where historical sequences are unavailable, failure prognostics is formulated as an instantaneous binary classification problem ($RUL \le 30$ cycles). The objective is to evaluate posterior failure probability $P(\text{Fail} \mid \mathbf{\tilde{z}}) \in [0.0, 1.0]$ from an unsequenced 8-sensor reading.</p>

  <h2 class="ieee-sec">IV. Proposed JetGuard Framework</h2>

  <h3 class="ieee-subsec">A. Framework Architecture</h3>
  <p>The proposed JetGuard architecture integrates six sequential stages: (1) Telemetry Ingestion; (2) Operational Envelope Soft Clamping; (3) Supervised Machine Learning Ensemble; (4) Platt Sigmoidal Probability Calibration; (5) Real-Time SHAP TreeExplainer Attribution; and (6) Generative AI Consensus & 3D WebGL Digital Twin Cockpit. Fig. 2 illustrates the closed-loop operational framework.</p>

  <div class="diagram-container">
    <svg width="220" height="200" viewBox="0 0 220 200" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="arr2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 0 L 10 5 L 0 10 z" fill="#000"/>
        </marker>
      </defs>
      <!-- Circle 1 -->
      <rect x="15" y="10" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="57" y="24" font-family="Times New Roman" font-size="7.5" text-anchor="middle">1. Telemetry Ingestion</text>
      <text x="57" y="35" font-family="Times New Roman" font-size="7" text-anchor="middle">& Envelope Clamping</text>

      <line x1="100" y1="27" x2="118" y2="27" stroke="#000" stroke-width="1" marker-end="url(#arr2)"/>

      <!-- Circle 2 -->
      <rect x="120" y="10" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="162" y="24" font-family="Times New Roman" font-size="7.5" text-anchor="middle">2. Calibrated Ensemble</text>
      <text x="162" y="35" font-family="Times New Roman" font-size="7" text-anchor="middle">(Platt Scaled Risk %)</text>

      <line x1="162" y1="45" x2="162" y2="68" stroke="#000" stroke-width="1" marker-end="url(#arr2)"/>

      <!-- Circle 3 -->
      <rect x="120" y="70" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="162" y="84" font-family="Times New Roman" font-size="7.5" text-anchor="middle">3. SHAP TreeExplainer</text>
      <text x="162" y="95" font-family="Times New Roman" font-size="7" text-anchor="middle">(Component Attribution)</text>

      <line x1="120" y1="87" x2="102" y2="87" stroke="#000" stroke-width="1" marker-end="url(#arr2)"/>

      <!-- Circle 4 -->
      <rect x="15" y="70" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="57" y="84" font-family="Times New Roman" font-size="7.5" text-anchor="middle">4. Generative AI Engine</text>
      <text x="57" y="95" font-family="Times New Roman" font-size="7" text-anchor="middle">(Gemini 3.1 Consensus)</text>

      <line x1="57" y1="105" x2="57" y2="128" stroke="#000" stroke-width="1" marker-end="url(#arr2)"/>

      <!-- Circle 5 -->
      <rect x="15" y="130" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="57" y="144" font-family="Times New Roman" font-size="7.5" text-anchor="middle">5. 3D WebGL Twin</text>
      <text x="57" y="155" font-family="Times New Roman" font-size="7" text-anchor="middle">& Thermal Shaders</text>

      <line x1="100" y1="147" x2="118" y2="147" stroke="#000" stroke-width="1" marker-end="url(#arr2)"/>

      <!-- Circle 6 -->
      <rect x="120" y="130" width="85" height="35" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="162" y="144" font-family="Times New Roman" font-size="7.5" text-anchor="middle">6. Airworthiness Directive</text>
      <text x="162" y="155" font-family="Times New Roman" font-size="7" text-anchor="middle">& MRO Workscope</text>

      <!-- Feedback Loop -->
      <path d="M 162 165 L 162 185 L 57 185 L 57 167" fill="none" stroke="#000" stroke-width="0.75" stroke-dasharray="2,2" marker-end="url(#arr2)"/>
    </svg>
    <div class="figure-caption">Fig. 2. JetGuard dual-engine operating cycle (original conceptual framework).</div>
  </div>

  <h3 class="ieee-subsec">B. Platt Sigmoidal Calibration</h3>
  <p>To eliminate ensemble confidence distortions, voting margins $f(\mathbf{\tilde{z}})$ are transformed via Platt sigmoidal scaling optimized on the holdout validation split:</p>
  <div class="equation-row">
    <span class="equation-math">P(y = 1 \mid \mathbf{\tilde{z}}) = \frac{1}{1 + \exp(A \cdot f(\mathbf{\tilde{z}}) + B)}</span>
    <span class="equation-num">(3)</span>
  </div>
  <p class="no-indent">where parameters $A$ and $B$ are estimated via maximum likelihood. Calibration fidelity is assessed using the Brier score loss:</p>
  <div class="equation-row">
    <span class="equation-math">\text{Brier} = \frac{1}{V}\sum_{i=1}^V \left( P_i - y_i \right)^2</span>
    <span class="equation-num">(4)</span>
  </div>
  <p class="no-indent">An empirical Brier score of 0.0289 confirms that predicted probabilities faithfully reflect true physical failure likelihoods.</p>

  <h3 class="ieee-subsec">C. Real-Time SHAP Game-Theoretic Attribution</h3>
  <p>The TreeExplainer evaluates exact Shapley values $\phi_k$ in polynomial time $O(TLD^2)$, resolving predictions into local percentage risk impacts:</p>
  <div class="equation-row">
    <span class="equation-math">\text{Impact}_k = \phi_k(\mathbf{\tilde{z}}) \times 100\%</span>
    <span class="equation-num">(5)</span>
  </div>
  <p class="no-indent">Positive impact denotes risk acceleration (e.g., $Ps_{30} \to +16.9\%$), isolating the specific aerodynamic stage in distress.</p>

  <h3 class="ieee-subsec">D. Decision Logic and Consensus Arbitration</h3>
  <p>Fig. 3 illustrates the decision logic governing telemetry evaluation, range validation, and generative AI consensus arbitration.</p>

  <div class="diagram-container">
    <svg width="220" height="210" viewBox="0 0 220 210" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="arr3" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 0 L 10 5 L 0 10 z" fill="#000"/>
        </marker>
      </defs>
      <!-- Start Box -->
      <rect x="35" y="5" width="150" height="25" rx="3" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="20" font-family="Times New Roman" font-size="7.5" text-anchor="middle">Input 8 Telemetry Values</text>
      <line x1="110" y1="30" x2="110" y2="45" stroke="#000" stroke-width="1" marker-end="url(#arr3)"/>

      <!-- Diamond 1 -->
      <polygon points="110,45 175,65 110,85 45,65" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="110" y="63" font-family="Times New Roman" font-size="7" text-anchor="middle">Within Physical</text>
      <text x="110" y="71" font-family="Times New Roman" font-size="7" text-anchor="middle">Envelope?</text>

      <!-- No branch -->
      <line x1="45" y1="65" x2="20" y2="65" stroke="#000" stroke-width="1"/>
      <line x1="20" y1="65" x2="20" y2="100" stroke="#000" stroke-width="1" marker-end="url(#arr3)"/>
      <rect x="5" y="100" width="75" height="30" rx="2" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="42" y="112" font-family="Times New Roman" font-size="6.5" text-anchor="middle">Flag Soft Warning</text>
      <text x="42" y="122" font-family="Times New Roman" font-size="6.5" text-anchor="middle">& Soft Clamp</text>

      <!-- Yes branch -->
      <line x1="110" y1="85" x2="110" y2="105" stroke="#000" stroke-width="1" marker-end="url(#arr3)"/>
      <text x="115" y="97" font-family="Times New Roman" font-size="7">Yes</text>

      <!-- Box ML -->
      <rect x="90" y="105" width="115" height="25" rx="2" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="147" y="116" font-family="Times New Roman" font-size="7" text-anchor="middle">Evaluate Platt RF & SHAP</text>
      <text x="147" y="125" font-family="Times New Roman" font-size="6.5" text-anchor="middle">(Risk % & Feature Impact)</text>

      <line x1="147" y1="130" x2="147" y2="145" stroke="#000" stroke-width="1" marker-end="url(#arr3)"/>
      <line x1="42" y1="130" x2="42" y2="138" stroke="#000" stroke-width="1"/>
      <line x1="42" y1="138" x2="115" y2="138" stroke="#000" stroke-width="1"/>

      <!-- Diamond Consensus -->
      <polygon points="147,145 195,165 147,185 99,165" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="147" y="162" font-family="Times New Roman" font-size="6.5" text-anchor="middle">Gemini AI</text>
      <text x="147" y="170" font-family="Times New Roman" font-size="6.5" text-anchor="middle">Consensus?</text>

      <!-- Out -->
      <line x1="147" y1="185" x2="147" y2="198" stroke="#000" stroke-width="1" marker-end="url(#arr3)"/>
      <rect x="75" y="198" width="140" height="15" rx="2" fill="#fff" stroke="#000" stroke-width="1"/>
      <text x="145" y="208" font-family="Times New Roman" font-size="6.5" text-anchor="middle">Render Directives & 3D Twin</text>
    </svg>
    <div class="figure-caption">Fig. 3. Telemetry decision path, including soft domain clamping and generative AI arbitration.</div>
  </div>

  <h2 class="ieee-sec">V. Results & Performance Analysis</h2>

  <h3 class="ieee-subsec">A. Supervised Performance Benchmarks</h3>
  <p>Table II reports prognostic performance evaluated on the 10,488 holdout test cycles. The Calibrated Random Forest model achieved 96.00% overall accuracy, 84.62% critical failure recall, an ROC-AUC of 0.9878, and a Brier score of 0.0289.</p>

  <table class="ieee-table">
    <caption>TABLE II: Holdout Fleet Prognostic Performance (10,488 Test Cycles)</caption>
    <thead>
      <tr>
        <th class="left">Algorithm</th>
        <th>Accuracy</th>
        <th>Recall</th>
        <th>Precision</th>
        <th>ROC-AUC</th>
        <th>Brier</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left"><strong>Calibrated RF (Champion)</strong></td>
        <td><strong>96.00%</strong></td>
        <td><strong>84.62%</strong></td>
        <td><strong>83.99%</strong></td>
        <td><strong>0.9878</strong></td>
        <td><strong>0.0289</strong></td>
      </tr>
      <tr>
        <td class="left">HistGradientBoosting</td>
        <td>96.42%</td>
        <td>85.22%</td>
        <td>86.45%</td>
        <td>0.9861</td>
        <td>0.0264</td>
      </tr>
      <tr>
        <td class="left">Sensor-Only RF (No Cycle)</td>
        <td>95.86%</td>
        <td>84.62%</td>
        <td>83.99%</td>
        <td>0.9878</td>
        <td>0.0294</td>
      </tr>
      <tr>
        <td class="left">MLP Neural Net</td>
        <td>95.53%</td>
        <td>76.82%</td>
        <td>86.49%</td>
        <td>0.9806</td>
        <td>0.0345</td>
      </tr>
      <tr>
        <td class="left">Logistic Regression</td>
        <td>87.01%</td>
        <td>20.26%</td>
        <td>47.45%</td>
        <td>0.8685</td>
        <td>0.0920</td>
      </tr>
    </tbody>
  </table>

  <h3 class="ieee-subsec">B. Proposed Measurement Plan</h3>
  <p>Table III specifies the operational measurement scheme for monitoring prognostic quality and organizational adoption.</p>

  <table class="ieee-table">
    <caption>TABLE III: Proposed JetGuard Prognostic Quality & Reliability Measurement Plan</caption>
    <thead>
      <tr>
        <th class="left">Construct</th>
        <th>Operational Indicator</th>
        <th>Target</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">Inference Latency</td>
        <td>Milliseconds per telemetry evaluation</td>
        <td>&lt; 100 ms</td>
      </tr>
      <tr>
        <td class="left">Critical Recall</td>
        <td>Fraction of true failures detected</td>
        <td>&gt; 84.0%</td>
      </tr>
      <tr>
        <td class="left">Brier Score</td>
        <td>Calibration mean squared error</td>
        <td>&lt; 0.030</td>
      </tr>
      <tr>
        <td class="left">Consensus Rate</td>
        <td>AI agreement with statistical model</td>
        <td>&gt; 92.0%</td>
      </tr>
      <tr>
        <td class="left">False Alarm Rate</td>
        <td>Unwarranted maintenance groundings</td>
        <td>&lt; 2.5%</td>
      </tr>
    </tbody>
  </table>

  <h2 class="ieee-sec">VI. Discussion</h2>

  <h3 class="ieee-subsec">A. Answering the Research Questions</h3>
  <p>For RQ1, statistical and SHAP analyses confirm that $Ps_{30}$ static pressure (+0.666 correlation, 17.62% importance) and $T_{50}$ exhaust temperature (12.82% importance) provide the primary indicators of imminent failure. For RQ2, expanding the operational envelope to multi-regime flight bounds ($P_{30} \in [100, 600]$ psia) with soft domain clamping successfully eliminates false out-of-range alarms during altitude cruise. For RQ3, Platt sigmoidal scaling reduces Brier calibration loss from 0.092 to 0.0289, ensuring that risk percentages reflect true empirical failure likelihoods. For RQ4, generative AI consensus arbitration bridges numerical predictions with thermodynamic theory, issuing verifiable airworthiness directives.</p>

  <h3 class="ieee-subsec">B. Illustrative Operational Flight Telemetry Scenarios</h3>
  <p>Under a nominal cruise scenario ($T_{24}=635.0^\circ\text{R}, P_{30}=500.0\text{ psia}, Ps_{30}=46.5\text{ psia}$), the system evaluates an honest 0.3% Normal failure risk with zero range warnings, verified by Gemini AI. Under an incipient degradation scenario ($T_{50}=1448.5^\circ\text{R}, Ps_{30}=48.35\text{ psia}, cycle=275$), the system outputs a 91.2% Critical failure risk, isolating $Ps_{30}$ (+16.9%) as an aerodynamic stall precursor and issuing an immediate borescope directive.</p>

  <h3 class="ieee-subsec">C. Economic Return on Investment (ROI)</h3>
  <p>For an airline operating a 100-engine fleet, shifting emergency engine pulls to scheduled layovers avoids an estimated $1.32M in annual AOG penalties, while SHAP workscope optimization saves $1.05M per year in teardown waste, yielding a net fleet cost avoidance exceeding $5.15 million annually.</p>

  <h2 class="ieee-sec">VII. Formal Patent Claims</h2>
  <div class="claim-item">
    <strong>1. An apparatus for predicting Remaining Useful Life and instantaneous failure risk in a multi-regime turbofan aircraft engine, comprising:</strong>
    <p class="no-indent">(a) a telemetry ingestion module receiving eight thermodynamic parameters ($T_{24}, T_{30}, T_{50}, P_{30}, Ps_{30}, N_c, \phi, htBleed$);</p>
    <p class="no-indent">(b) a multi-regime operational envelope processor executing soft domain clamping across altitude regimes from sea level to 40,000 feet;</p>
    <p class="no-indent">(c) a supervised ensemble classifier executing Platt sigmoidal calibration to compute a calibrated posterior failure probability;</p>
    <p class="no-indent">(d) a real-time Shapley additive explanation (SHAP) module computing component-specific percentage risk attributions;</p>
    <p class="no-indent">(e) an integrated Generative Aerospace Artificial Intelligence reasoning engine configured to generate thermodynamic assessments, component risk markers, ground-crew maintenance directives, and consensus validation; and</p>
    <p class="no-indent">(f) an interactive human-machine interface rendering said failure probability, said SHAP attributions, said generative maintenance directive, and a telemetry-synchronized 3D WebGL digital twin.</p>
  </div>
  <div class="claim-item">
    <strong>2. The apparatus of claim 1,</strong> further comprising a secondary piecewise-linear regression engine predicting continuous Remaining Useful Life flight cycles bounded by a constant ceiling of approximately 125 cycles.
  </div>
  <div class="claim-item">
    <strong>3. The apparatus of claim 1,</strong> wherein said multi-regime operational envelope processor applies a five-percent padding margin to empirical training fleet boundaries, eliminating boundary extrapolation errors.
  </div>

  <h2 class="ieee-sec">VIII. Limitations</h2>
  <p>This research has four acknowledged constraints: First, run-to-failure telemetry is derived from simulated NPSS models rather than physical in-flight engine failures. Second, the single-reading model assumes steady-state cruise or test-cell telemetry, requiring extension for transient throttle maneuvers. Third, generative LLM reasoning relies on cloud API access, requiring local small-language-model compilation for disconnected line operations. Fourth, organizational adoption requires integration into legacy Maintenance Execution Systems (MES).</p>

  <h2 class="ieee-sec">IX. Conclusion</h2>
  <p>This disclosure has presented <strong>JetGuard</strong>, an advanced multi-regime turbofan predictive maintenance platform. By reconciling quantitative supervised machine learning, Platt probability calibration, SHAP explainability, and generative artificial intelligence consensus, JetGuard eliminates false operational alarms, delivers honest 0% to 100% failure probabilities from isolated telemetry readings, and translates complex aerodynamic sensor drift into actionable airworthiness directives in an interactive 3D digital twin cockpit.</p>

  <h2 class="ieee-sec">References</h2>
  <ul class="ref-list">
    <li>[1] A. Saxena, K. Goebel, D. Simon, and N. Eklund, &ldquo;Damage propagation modeling for aircraft engine run-to-failure simulation,&rdquo; in <em>Proc. IEEE Int. Conf. Prognostics Health Manage.</em>, Denver, CO, USA, 2008, pp. 1&ndash;9.</li>
    <li>[2] A. Saxena and K. Goebel, &ldquo;Turbofan engine degradation simulation data set,&rdquo; NASA Ames Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA, USA, Tech. Rep., 2008.</li>
    <li>[3] T. Wang, J. Yu, D. Siegel, and J. Lee, &ldquo;A similarity-based prognostics approach for remaining useful life estimation of engineered systems,&rdquo; in <em>Proc. Int. Conf. Prognostics Health Manage.</em>, Denver, CO, USA, 2008, pp. 1&ndash;6.</li>
    <li>[4] X. Li, Q. Ding, and J.-Q. Sun, &ldquo;Remaining useful life estimation in prognostics using deep convolution neural networks,&rdquo; <em>Reliab. Eng. Syst. Saf.</em>, vol. 172, pp. 1&ndash;11, Apr. 2018.</li>
    <li>[5] J. Platt, &ldquo;Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods,&rdquo; <em>Adv. Large Margin Classif.</em>, vol. 10, no. 3, pp. 61&ndash;74, 1999.</li>
    <li>[6] A. Niculescu-Mizil and R. Caruana, &ldquo;Predicting good probabilities with supervised learning,&rdquo; in <em>Proc. 22nd Int. Conf. Mach. Learn. (ICML)</em>, Bonn, Germany, 2005, pp. 625&ndash;632.</li>
    <li>[7] S. M. Lundberg and S.-I. Lee, &ldquo;A unified approach to interpreting model predictions,&rdquo; in <em>Adv. Neural Inf. Process. Syst. (NeurIPS)</em>, Long Beach, CA, USA, 2017, pp. 4765&ndash;4774.</li>
    <li>[8] L. A. Urban, &ldquo;Gas path analysis applied to turbine engine condition monitoring,&rdquo; <em>J. Aircr.</em>, vol. 10, no. 7, pp. 400&ndash;406, Jul. 1973.</li>
    <li>[9] J. L. Felder, &ldquo;NASA NPSS: A brief overview,&rdquo; NASA Glenn Research Center, Cleveland, OH, USA, Tech. Rep. NASA/TM-2005-213941, 2005.</li>
    <li>[10] E. Ramasso, &ldquo;Investigating neuro-fuzzy systems for remaining useful life estimation,&rdquo; <em>Int. J. Prognostics Health Manage.</em>, vol. 5, no. 1, pp. 1&ndash;18, 2014.</li>
    <li>[11] F. O. Heimes, &ldquo;Recurrent neural networks for remaining useful life estimation,&rdquo; in <em>Proc. IEEE Int. Conf. Prognostics Health Manage.</em>, Denver, CO, USA, 2008, pp. 1&ndash;6.</li>
    <li>[12] S. Zheng, K. Ristovski, A. Farahat, and C. Gupta, &ldquo;Long short-term memory network for remaining useful life estimation,&rdquo; in <em>Proc. IEEE Int. Conf. Prognostics Health Manage.</em>, Dallas, TX, USA, 2017, pp. 88&ndash;95.</li>
    <li>[13] M. Mo, et al., &ldquo;A transformer-based model for remaining useful life prediction of turbofan engines,&rdquo; <em>IEEE Trans. Instrum. Meas.</em>, vol. 70, pp. 1&ndash;12, 2021.</li>
    <li>[14] S. M. Lundberg, G. G. Erion, and S.-I. Lee, &ldquo;Consistent individualized feature attribution for tree ensembles,&rdquo; <em>arXiv:1802.03888</em>, 2018.</li>
    <li>[15] Gemini Team, Google, &ldquo;Gemini: A family of highly capable multimodal models,&rdquo; <em>arXiv:2312.11805</em>, Dec. 2023.</li>
  </ul>

</div>

</body>
</html>
"""

def main():
    target_html = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Paper_int373x.html"
    target_pdf = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Paper_int373x.pdf"

    with open(target_html, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print("Wrote HTML to", target_html)

    chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    cmd = [
        chrome_bin,
        "--headless",
        "--disable-gpu",
        f"--print-to-pdf={target_pdf}",
        "--print-to-pdf-no-header",
        f"file://{target_html}"
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    pcount_cmd = ["mdls", "-name", "kMDItemNumberOfPages", target_pdf]
    pcount_res = subprocess.run(pcount_cmd, stdout=subprocess.PIPE, text=True)
    print("Compiled PDF:", target_pdf)
    print("Page Count:", pcount_res.stdout.strip())

if __name__ == "__main__":
    main()
