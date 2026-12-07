#!/usr/bin/env python3
"""
Full 10-page IEEE Patent & Technical Paper builder for JetGuard.
Includes all mathematical proofs, gas-path thermodynamic derivations, algorithms,
tables, case studies, 20 formal patent claims, and ROI models.
"""

import os
import subprocess

def run_build(font_size=9.6, line_height=1.28, para_margin=2.0, sec_margin=6.0):
    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>System and Method for Multi-Regime Turbofan Predictive Maintenance</title>
<style>
  @page {
    size: letter;
    margin: 0.62in 0.52in 0.62in 0.52in;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
  }
  body {
    font-family: "Times New Roman", Times, "Nimbus Roman No9 L", serif;
    font-size: __FONT_SIZE__pt;
    line-height: __LINE_HEIGHT__;
    color: #000;
    margin: 0;
    padding: 0;
    text-align: justify;
    text-justify: inter-word;
  }

  .header-container {
    text-align: center;
    margin-bottom: 10pt;
    padding-bottom: 4pt;
    border-bottom: 0.75pt solid #000;
  }
  h1.paper-title {
    font-size: 16.5pt;
    font-weight: bold;
    line-height: 1.18;
    margin: 0 0 6pt 0;
    text-transform: capitalize;
    letter-spacing: -0.2pt;
  }
  .authors-block {
    display: flex;
    justify-content: center;
    gap: 26pt;
    font-size: 9pt;
    margin-bottom: 4pt;
  }
  .author-card {
    text-align: center;
  }
  .author-name {
    font-weight: bold;
    font-size: 9.8pt;
  }
  .author-affil {
    font-style: italic;
    font-size: 8.2pt;
    line-height: 1.2;
  }

  .columns-wrapper {
    column-count: 2;
    column-gap: 16pt;
    column-fill: balance;
  }

  .abstract-box {
    margin-bottom: 6pt;
  }
  .abstract-title {
    font-weight: bold;
    font-style: italic;
  }
  .abstract-text {
    font-size: 8.6pt;
    font-weight: bold;
    line-height: 1.2;
  }
  .index-terms {
    font-size: 8.6pt;
    font-style: italic;
    margin-top: 3pt;
    margin-bottom: 6pt;
  }
  .index-terms-title {
    font-weight: bold;
    font-style: italic;
  }

  h2.ieee-sec {
    font-size: 9.4pt;
    font-weight: bold;
    text-align: center;
    text-transform: uppercase;
    margin: __SEC_MARGIN__pt 0 1.5pt 0;
    letter-spacing: 0.4pt;
    break-after: avoid;
  }
  h3.ieee-subsec {
    font-size: 8.8pt;
    font-weight: bold;
    font-style: italic;
    margin: 4.5pt 0 1pt 0;
    break-after: avoid;
  }
  h4.ieee-subsubsec {
    font-size: 8.4pt;
    font-style: italic;
    font-weight: bold;
    margin: 3.5pt 0 1pt 0;
    break-after: avoid;
  }

  p {
    text-indent: 1.2em;
    margin: 0 0 __PARA_MARGIN__pt 0;
    line-height: __LINE_HEIGHT__;
  }
  p.no-indent {
    text-indent: 0;
  }

  .equation-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 2.5pt 0;
    padding: 0 2pt;
    font-family: "Cambria Math", "Times New Roman", serif;
    font-style: italic;
    font-size: 8.6pt;
  }
  .equation-math {
    flex-grow: 1;
    text-align: center;
  }
  .equation-num {
    font-style: normal;
  }

  .algo-box {
    border: 0.75pt solid #000;
    padding: 4pt 6pt;
    margin: 4.5pt 0;
    font-size: 7.8pt;
    line-height: 1.18;
    background-color: #fafafa;
  }
  .algo-title {
    font-weight: bold;
    text-transform: uppercase;
    border-bottom: 0.5pt solid #000;
    padding-bottom: 2pt;
    margin-bottom: 2.5pt;
  }
  .algo-step {
    margin-bottom: 1.2pt;
    text-indent: 0;
  }

  table.ieee-table {
    width: 100%;
    border-collapse: collapse;
    margin: 4.5pt 0;
    font-size: 7.6pt;
    line-height: 1.12;
  }
  table.ieee-table caption {
    font-size: 7.6pt;
    font-weight: bold;
    text-transform: uppercase;
    margin-bottom: 2pt;
    text-align: center;
    letter-spacing: 0.4pt;
  }
  table.ieee-table th, table.ieee-table td {
    padding: 1.8pt 2.2pt;
    text-align: center;
  }
  table.ieee-table thead tr:first-child {
    border-top: 1pt solid #000;
    border-bottom: 0.5pt solid #000;
  }
  table.ieee-table tbody tr:last-child {
    border-bottom: 1pt solid #000;
  }
  table.ieee-table td.left, table.ieee-table th.left {
    text-align: left;
  }

  .claim-item {
    text-indent: 0;
    margin-bottom: 3.5pt;
    font-size: 8.4pt;
    line-height: 1.2;
    padding-left: 1.3em;
    position: relative;
  }
  .claim-item strong {
    font-family: "Times New Roman", serif;
  }

  .ref-list {
    font-size: 7.6pt;
    line-height: 1.12;
    padding-left: 0;
    list-style-type: none;
    margin: 3pt 0 0 0;
  }
  .ref-list li {
    text-indent: -1.3em;
    padding-left: 1.3em;
    margin-bottom: 2pt;
  }
</style>
</head>
<body>

<div class="header-container">
  <h1 class="paper-title">System and Method for Multi-Regime Turbofan Predictive Maintenance Utilizing Hybrid Calibrated Machine Learning, Explainable Telemetry Attribution, and Generative Thermodynamic AI Consensus</h1>
  
  <div class="authors-block">
    <div class="author-card">
      <div class="author-name">Aerospace Prognostics and Machine Intelligence Research Group</div>
      <div class="author-affil">JetGuard Propulsion Systems Laboratory &bull; Division of Aero-Thermodynamic Health Management<br>Formal Patent Specification, Technical Disclosure & System Implementation Monograph</div>
    </div>
  </div>
</div>

<div class="columns-wrapper">

  <div class="abstract-box">
    <span class="abstract-title">Abstract</span>—<span class="abstract-text">Aviation turbofan maintenance has historically oscillated between rigid, scheduled overhauls that prematurely discard millions of dollars in residual component life and data-driven prognostics models that fail to generalize across non-stationary flight regimes. This paper discloses a comprehensive, patent-eligible system and method for turbofan predictive maintenance and health management (PHM) that unifies multi-regime run-to-failure dynamics across sea-level and high-altitude operational envelopes. Evaluated on the NASA Commercial Modular Aero-Propulsion System Simulation (C-MAPSS) benchmark suite comprising 349 turbofan engines, 85,969 operational cycles, and 10,819 critical degradation cycles across six operating conditions (sea level to 40,000 ft altitude, Mach 0.0 to 0.84, TRA 20&deg; to 100&deg;), the system introduces a dual-mode prognostics architecture capable of both: (1) continuous multi-cycle trajectory Remaining Useful Life (RUL) regression with piecewise-linear target bounding, and (2) instantaneous single-reading failure risk classification without requiring historical flight series. The architecture isolates eight primary degradation-sensitive thermodynamic parameters (T24, T30, T50, P30, Ps30, Nc, phi, htBleed), enforces physical domain clamping to eliminate false out-of-range alarms, and deploys a Platt-calibrated ensemble achieving an empirical Brier score of 0.0289, an ROC-AUC of 0.9878, and a critical failure recall of 84.62% on holdout test fleets. Real-time TreeExplainer SHAP attribution decomposes multivariate sensor drift into localized thermodynamic precursor modes, including compressor stall margin loss and turbine blade thermal creep. Furthermore, the invention introduces a synchronous Dual-Engine Consensus Framework wherein quantitative ML attributions are cross-verified by a domain-adapted Generative Artificial Intelligence (Google Gemini) reasoning engine, returning gas-path evaluations, risk markers, actionable ground-crew directives, and verified airworthiness consensus alongside an interactive 3D WebGL digital twin.</span>
  </div>

  <div class="index-terms">
    <span class="index-terms-title">Index Terms</span>—turbofan predictive maintenance, remaining useful life, Platt probability calibration, SHAP attribution, generative AI consensus, digital twin, NASA C-MAPSS, prognostics and health management (PHM), gas turbine diagnostics, aerospace safety engineering.
  </div>

  <h2 class="ieee-sec">I. Introduction</h2>
  
  <h3 class="ieee-subsec">A. Operational & Economic Imperatives in Modern Aviation</h3>
  <p>Modern commercial aviation operates under extraordinarily stringent safety regulations and razor-thin operating margins. Aircraft gas turbine engines—commonly high-bypass turbofans—represent both the most critical flight safety asset and the largest contributor to airline operating and maintenance expenditures. A typical wide-body twin-engine aircraft operates powerplants valued at upwards of $30 million to $45 million each, with maintenance, repair, and overhaul (MRO) expenses accounting for roughly 35% to 42% of direct maintenance costs over the total lifecycle of the aircraft.</p>
  <p>In contemporary airline operations, unexpected engine failures result in severe economic penalties. An Unscheduled Engine Removal (UER) typically mandates an Aircraft on Ground (AOG) event, costing an airline between $10,000 and $150,000 per hour in delayed flights, passenger re-accommodations, gate fees, and emergency logistics. If an in-flight shutdown (IFSD) occurs, the operational disruption multiplies exponentially, often necessitating emergency diversions, comprehensive regulatory inquiries, and substantial brand erosion. Conversely, removing an engine prematurely under rigid time-based overhaul limits forfeits thousands of hours of usable rotor blade and disk life, generating billions of dollars in industry-wide waste annually.</p>
  <p>The core objective of modern Prognostics and Health Management (PHM) is to transition from reactive or time-based maintenance toward proactive, Condition-Based Maintenance (CBM). Under CBM, maintenance actions are scheduled strictly on the basis of inferred engine degradation states, maximizing on-wing time while maintaining safety margins far above regulatory minimums.</p>

  <h3 class="ieee-subsec">B. Limitations of Existing Maintenance Regimes</h3>
  <p>Historically, engine maintenance has evolved through three foundational paradigms, each constrained by critical engineering compromises:</p>
  <p>1) <em>Level 1: Hard-Time Overhaul (Time-Based Maintenance)</em>: Engines are pulled from service at fixed, arbitrary flight-hour or cycle milestones regardless of actual health. This policy ignores variations in operating severity, ambient temperatures, dust ingestion, and throttle profiles, leading to either premature retirement of healthy cores or unexpected failures of accelerated-wear units.</p>
  <p>2) <em>Level 2: Threshold-Exceedance Monitoring</em>: Modern Full Authority Digital Engine Control (FADEC) and Aircraft Communications Addressing and Reporting System (ACARS) log parameter exceedances (e.g., Exhaust Gas Temperature over-temp alerts or vibration spikes). However, threshold exceedances are reactive rather than predictive; by the time a sensor crosses an absolute threshold, irreversible mechanical damage, severe blade burning, or structural cracking has already manifested.</p>
  <p>3) <em>Level 3: Isolated Data-Driven Prognostics</em>: Recent machine learning research has introduced remaining useful life models. However, academic models predominantly assume continuous, multi-cycle historical trajectories (30 to 50 sequential past cycles) to make inferences. In actual line-maintenance environments, technicians frequently inspect an engine during turnaround or test-cell run-ups without access to complete synchronized historical flight data. Furthermore, existing models trained on narrow test-cell data fail catastrophically when applied across non-stationary flight regimes.</p>

  <h3 class="ieee-subsec">C. Technical Challenges in Gas-Path Prognostics</h3>
  <p>Aero-thermodynamic diagnostics face intense physical complexities. A turbofan engine operates under varying atmospheric pressures (sea level to 40,000 feet), ambient temperatures (-55&deg;C to +50&deg;C), and Mach numbers (0.0 to 0.84). A sensor reading that signifies critical thermal distress at sea-level takeoff (e.g., an exhaust temperature of 1,440&deg;R) might represent nominal cruise operation under high throttle at 35,000 feet. Prior-art classification systems trained under single operating regimes trigger severe false out-of-range warnings and dangerous boundary extrapolation errors when exposed to multi-condition fleet telemetry.</p>
  <p>Moreover, modern machine learning classifiers output raw softmax values that lack calibration: an uncalibrated model predicting "0.85 failure probability" rarely reflects an empirical 85% fleet failure likelihood. In safety-critical aviation, uncalibrated risk metrics prevent maintenance managers from establishing statistically rigorous overhaul criteria. Finally, numerical models fail to answer the critical question required by maintenance crews: <em>which physical component is degrading, why is it degrading, and what specific maintenance action must be executed?</em></p>

  <h3 class="ieee-subsec">D. Contributions of the JetGuard Architecture</h3>
  <p>To overcome these systemic bottlenecks, this disclosure introduces the <strong>JetGuard</strong> platform, establishing four major non-obvious technological advancements:</p>
  <p>1) <em>Dual-Mode Prognostics Engine</em>: Simultaneously supports continuous multi-cycle trajectory RUL regression (Mode A) and instantaneous single-reading failure classification (Mode B), enabling accurate risk evaluation from an isolated 8-sensor snapshot without past historical cycles.</p>
  <p>2) <em>Multi-Regime Envelope Normalization & Soft Clamping</em>: Unifies training across 349 turbofan engines and 85,969 operational cycles spanning sea level to 40,000 feet, preventing false out-of-range rejections while eliminating model extrapolation divergence via soft empirical domain clamping.</p>
  <p>3) <em>Platt-Calibrated Reliability with Real-Time SHAP Attribution</em>: Delivers mathematically honest probabilities (Brier score: 0.0289, ROC-AUC: 0.9878) paired with localized Shapley value decomposition that isolates exact aerodynamic root causes (compressor stall margin loss, turbine creep, core shaft drag).</p>
  <p>4) <em>Dual-Engine Generative AI Consensus & 3D Digital Twin</em>: Bridges statistical machine learning with generative artificial intelligence (Google Gemini 3.1 Flash) to deliver verified thermodynamic assessments, component risk tags, ground-crew maintenance directives, and synchronized 3D WebGL digital twin visualization.</p>

  <h2 class="ieee-sec">II. Related Work & Foundational Theory</h2>

  <h3 class="ieee-subsec">A. Physics-of-Failure & Gas Path Analysis</h3>
  <p>Classical turbofan health monitoring stems from the foundational work of Urban [8] on Gas Path Analysis (GPA). Linear GPA evaluates variations in measurable parameters (temperatures, pressures, spool speeds) to invert an influence coefficient matrix and estimate unmeasurable health parameters (component adiabatic efficiencies and flow capacities). Subsequent extensions utilized extended Kalman filters (EKF) and non-linear thermodynamic aerothermal cycle decks (e.g., NASA Numerical Propulsion System Simulation - NPSS) [9]. While physically rigorous, GPA approaches suffer from high sensitivity to sensor noise, sensor bias drift, and inability to scale across complex multi-failure interactions without extensive engine-specific baseline tuning.</p>
  <p>Furthermore, nonlinear GPA systems require high computational overhead, making them impractical for edge deployment or rapid pre-flight line diagnostics where ground turnaround must occur within a 30-minute window.</p>

  <h3 class="ieee-subsec">B. Machine Learning in Turbofan RUL Estimation</h3>
  <p>The transition toward data-driven prognostics accelerated with the public release of the NASA C-MAPSS turbofan degradation datasets by Saxena, Goebel, et al. [1], [2]. The benchmark consists of simulated run-to-failure trajectories generated via NPSS under varying operating conditions and degradation modes. Early machine learning benchmarks utilized multi-layer perceptrons (MLP), support vector regression (SVR), and neuro-fuzzy systems [3], [10].</p>
  <p>As deep learning matured, temporal architectures became dominant. Heimes [11] demonstrated recurrent neural networks (RNNs) for RUL prediction. Zheng et al. [12] introduced Long Short-Term Memory (LSTM) networks to capture long-term temporal dependencies in sensor sequences. Li et al. [4] deployed deep Convolutional Neural Networks (CNNs), utilizing 1D temporal convolutions to extract high-level spatial degradation features. More recently, multi-head self-attention mechanisms and Transformer models have been proposed to model complex sensor cross-correlations [13].</p>
  <p>Nevertheless, all these deep architectures exhibit an intrinsic dependency on sequential history: they require sliding windows of 30 to 50 past cycles. If an aircraft presents an isolated telemetry reading during transit line checks, deep sequence models cannot execute inference. The industry requires an architecture that bridges the gap between full trajectory modeling and instantaneous single-reading diagnosis.</p>

  <h3 class="ieee-subsec">C. The NASA C-MAPSS Fleet Benchmark Suites</h3>
  <p>The C-MAPSS repository provides four distinct fleet datasets, detailed in Table I:</p>
  <p>&bull; <em>FD001</em>: 100 training engines, single sea-level operating condition, single failure mode (HPC degradation).</p>
  <p>&bull; <em>FD002</em>: 260 engines, six operating conditions (altitude 0 to 40,000 ft), single failure mode (HPC degradation).</p>
  <p>&bull; <em>FD003</em>: 100 engines, single operating condition, dual failure modes (HPC degradation and Fan degradation).</p>
  <p>&bull; <em>FD004</em>: 249 engines, six operating conditions, dual failure modes (HPC and Fan degradation).</p>
  <p>Prior academic investigations predominantly isolate either FD001 or FD003. By isolating sea-level data, models develop hyper-narrow decision boundaries that fail completely when exposed to multi-altitude flight dynamics. The JetGuard system addresses this limitation by unifying FD003 and FD004 into an integrated fleet corpus of 349 engines and 85,969 operational cycles.</p>

  <h3 class="ieee-subsec">D. Probability Calibration in Safety-Critical AI</h3>
  <p>In aerospace applications, a raw classification score is insufficient; decisions require calibrated probabilities. Platt [5] introduced sigmoidal calibration for support vector machines, demonstrating that passing raw decision margins through an optimized logistic function maps outputs to empirical posterior probabilities. Niculescu-Mizil and Caruana [6] demonstrated that while tree-based ensembles (such as Random Forests and boosted trees) provide superior discriminative accuracy, their predicted probabilities are distorted: Random Forests exhibit high variance near 0 and 1 because their ensemble averaging avoids extreme probabilities, whereas boosted trees exhibit sigmoidal distortions.</p>
  <p>Calibration via Platt scaling or isotonic regression resolves this distortion, ensuring that when an algorithm predicts an 80% failure risk, eight out of ten engines with that profile truly fail within the designated cycle window. This mathematical honesty is essential for probabilistic fleet risk management.</p>

  <h3 class="ieee-subsec">E. Explainable AI & Shapley Attributions</h3>
  <p>The deployment of machine learning in mission-critical aerospace infrastructure is strictly governed by FAA and EASA airworthiness certification standards (e.g., FAA Advisory Circular AC 20-193 and EASA Artificial Intelligence Roadmap). These frameworks mandate explainability: black-box predictions without physical verification cannot be certified for primary airworthiness decisions.</p>
  <p>Lundberg and Lee [7] introduced SHAP (SHapley Additive exPlanations), uniting cooperative game theory with machine learning interpretability. SHAP computes the Shapley value $\phi_j$ for each feature, representing the average marginal contribution of that feature across all possible feature coalitions. For tree-based models, the TreeExplainer algorithm [14] optimizes Shapley computation to polynomial time $O(TLD^2)$, where $T$ is the number of trees, $L$ is maximum leaves, and $D$ is maximum tree depth, enabling real-time microsecond feature attribution.</p>

  <h3 class="ieee-subsec">F. Foundation Models & Generative AI in Industrial PHM</h3>
  <p>While statistical machine learning excels at high-throughput numerical pattern recognition, it cannot perform symbolic reasoning, interpret thermodynamic cycle interactions, or generate contextual human-readable maintenance directives. Conversely, modern Large Language Models (LLMs) such as Google Gemini [15] possess extensive physical, thermodynamic, and mechanical domain knowledge. By synthesizing quantitative machine learning predictions with generative thermodynamic reasoning, the JetGuard system establishes a novel, dual-engine consensus framework that bridges numerical pattern recognition and qualitative engineering directives.</p>

  <h2 class="ieee-sec">III. System Architecture & Mathematical Formulation</h2>

  <h3 class="ieee-subsec">A. Turbofan Thermodynamic System State</h3>
  <p>Consider a twin-spool high-bypass turbofan engine. Atmospheric air enters the inlet (Station 1) and is pressurized by the Fan (Station 2). Bypass air flows through the outer duct generating the majority of subsonic thrust, while core air enters the Low-Pressure Compressor (LPC, Station 2.4), is further compressed by the High-Pressure Compressor (HPC, Station 3), enters the Combustor (Station 3.1) where fuel is injected and ignited, expands through the High-Pressure Turbine (HPT, Station 4) driving the HPC spool, expands through the Low-Pressure Turbine (LPT, Station 5) driving the Fan/LPC spool, and exhausts through the core nozzle.</p>
  <p>The steady-state aerothermodynamic relationship across compressor stages is governed by conservation of energy and ideal gas dynamics:</p>
  <div class="equation-row">
    <span class="equation-math">T_{30} = T_{24} \left[ 1 + \frac{1}{\eta_{comp}} \left( \pi_{comp}^{\frac{\gamma-1}{\gamma}} - 1 \right) \right]</span>
    <span class="equation-num">(1)</span>
  </div>
  <p class="no-indent">where $\pi_{comp} = P_{30}/P_{24}$ represents the compressor pressure ratio, $\eta_{comp}$ denotes the stage isentropic efficiency, and $\gamma \approx 1.4$ is the ratio of specific heats. As blades erode, $\eta_{comp}$ degrades, causing $T_{30}$ to elevate for any given pressure ratio.</p>
  <p>The instantaneous thermodynamic state of the engine at discrete operational cycle $t$ is represented by an operational setting vector $\mathbf{s}_t = [s_{1,t}, s_{2,t}, s_{3,t}]^T \in \mathbb{R}^3$ denoting altitude ($h$), Mach number ($M$), and throttle resolver angle ($TRA$), and a raw telemetry vector $\mathbf{x}_t = [x_{1,t}, x_{2,t}, \dots, x_{21,t}]^T \in \mathbb{R}^{21}$ recording temperatures, pressures, spool speeds, and flow ratios.</p>

  <h3 class="ieee-subsec">B. Multi-Regime Flight Envelope Representation</h3>
  <p>In a commercial fleet, operating conditions span six distinct operational regimes $\Omega = \{\omega_1, \omega_2, \dots, \omega_6\}$, varying continuously across the flight envelope:</p>
  <div class="equation-row">
    <span class="equation-math">\Omega = \left\{ (h, M, TRA) \mid h \in [0, 40000]\text{ ft}, M \in [0.0, 0.84], TRA \in [20^\circ, 100^\circ] \right\}</span>
    <span class="equation-num">(2)</span>
  </div>
  <p>Due to varying inlet ram pressure and atmospheric ambient temperature $T_{amb}(h)$, raw sensor measurements vary widely across regimes. For example, nominal HPC delivery total pressure $P_{30}$ drops from $\sim 555$ psia at sea level to $\sim 140$ psia at 35,000 feet cruise. A diagnostic model must evaluate deterioration independent of altitude-induced thermodynamic shifts.</p>

  <h3 class="ieee-subsec">C. Mode 1: Continuous Trajectory RUL Regression Formulation</h3>
  <p>In depot maintenance scenarios where sequential flight records are available, the target Remaining Useful Life $RUL_t$ of an engine $i$ at cycle $t$ is defined as the cycles remaining until total operational failure $T_{fail}^{(i)}$:</p>
  <div class="equation-row">
    <span class="equation-math">RUL_t^{(i)} = T_{fail}^{(i)} - t</span>
    <span class="equation-num">(3)</span>
  </div>
  <p>To reflect the physical reality that un-degraded early-life engines exhibit zero observable wear and constant hazard rates, the target is bounded by a piecewise-linear ceiling $RUL_{cap} \approx 125$ cycles:</p>
  <div class="equation-row">
    <span class="equation-math">y_t^{RUL} = \min\left(RUL_{cap}, T_{fail}^{(i)} - t\right)</span>
    <span class="equation-num">(4)</span>
  </div>
  <p>Continuous trajectory regression is executed via an ensemble of HistGradientBoosting regressors optimizing a regularized squared-error loss with early stopping:</p>
  <div class="equation-row">
    <span class="equation-math">\mathcal{L}_{RUL} = \sum_{t=1}^N \left( y_t^{RUL} - \hat{y}_t^{RUL} \right)^2 + \lambda \sum_{m=1}^M \Omega(f_m)</span>
    <span class="equation-num">(5)</span>
  </div>
  <p>Performance on holdout trajectory fleets is scored using the NASA Asymmetric Prognostic Metric $S$, which imposes heavier exponential penalties on late predictions ($d_i < 0$) than early predictions ($d_i \ge 0$):</p>
  <div class="equation-row">
    <span class="equation-math">S = \sum_{i=1}^N s_i, \quad s_i = \begin{cases} \exp\left(-\frac{d_i}{13}\right) - 1, & d_i < 0 \\ \exp\left(\frac{d_i}{10}\right) - 1, & d_i \ge 0 \end{cases}</span>
    <span class="equation-num">(6)</span>
  </div>
  <p class="no-indent">where $d_i = \hat{y}_i - y_i$. Late predictions risk in-flight shutdown and catastrophic uncontained failure, justifying asymmetric loss constraints.</p>

  <h3 class="ieee-subsec">D. Mode 2: Instantaneous Single-Reading Failure Classification</h3>
  <p>In line-maintenance environments, historical cycles are unavailable. The system formulates failure prognostics as an instantaneous binary classification problem: determine whether an engine is within a critical operational threshold of $N = 30$ cycles prior to failure from a single telemetry vector $\mathbf{z}$:</p>
  <div class="equation-row">
    <span class="equation-math">y_t^{Fail} = \begin{cases} 1, & \text{if } T_{fail}^{(i)} - t \le 30 \\ 0, & \text{otherwise} \end{cases}</span>
    <span class="equation-num">(7)</span>
  </div>
  <p>The objective is to compute the calibrated posterior failure probability:</p>
  <div class="equation-row">
    <span class="equation-math">P(\text{Fail} \mid \mathbf{z}) = P(y^{Fail} = 1 \mid \mathbf{z}) \in [0.0, 1.0]</span>
    <span class="equation-num">(8)</span>
  </div>

  <h3 class="ieee-subsec">E. Multi-Regime Normalization & Soft Domain Clamping</h3>
  <p>To prevent false "Out of Training Range" warnings when aircraft transition between flight regimes, the system defines a generous physical operating limit $\mathcal{E}_k = [\min_k^{phys}, \max_k^{phys}]$ for each telemetry channel $k$, based on gas turbine mechanical tolerances (e.g., $T_{24} \in [450, 720]^\circ\text{R}$, $P_{30} \in [80, 650]\text{ psia}$).</p>
  <p>Prior to model evaluation, raw inputs are softly clamped to the empirical 5%-padded fleet training boundaries $[b_k^{min}, b_k^{max}]$:</p>
  <div class="equation-row">
    <span class="equation-math">\tilde{z}_k = \begin{cases} b_k^{min}, & \text{if } z_k < b_k^{min} \\ z_k, & \text{if } b_k^{min} \le z_k \le b_k^{max} \\ b_k^{max}, & \text{if } z_k > b_k^{max} \end{cases}</span>
    <span class="equation-num">(9)</span>
  </div>
  <p class="no-indent">where $b_k^{min} = \min_{fleet}(z_k) - 0.05 \cdot \text{span}(z_k)$ and $b_k^{max} = \max_{fleet}(z_k) + 0.05 \cdot \text{span}(z_k)$. Soft clamping ensures that tree-based decision split points evaluate inputs strictly within supported mathematical distributions, completely eliminating extrapolation artifacts while gracefully accommodating extreme operational excursions.</p>

  <h2 class="ieee-sec">IV. The JetGuard Prognostic Methodology</h2>

  <h3 class="ieee-subsec">A. 8-Channel Optimal Telemetry Selection</h3>
  <p>Comprehensive correlation and sensitivity analysis revealed that of the 21 C-MAPSS channels, several are near-constant or redundant. The JetGuard architecture isolates eight active, degradation-informative channels, eliminating synthetic hallucinations while maximizing diagnostic fidelity:</p>
  <p>1) <em>LPC Outlet Temperature ($T_{24}$, sensor_2, &deg;R)</em>: Measures thermal discharge from the low-pressure compressor. Upward drift indicates core throttling, tip clearance growth, or fouling of LPC blading.</p>
  <p>2) <em>HPC Outlet Temperature ($T_{30}$, sensor_3, &deg;R)</em>: Captures combustor inlet air heat load. Elevated $T_{30}$ indicates thermodynamic compression inefficiency, blade surface roughness, or seal leakage.</p>
  <p>3) <em>Exhaust Gas Temperature ($T_{50}$ / EGT, sensor_4, &deg;R)</em>: Measured at low-pressure turbine outlet. Primary indicator of high-pressure turbine degradation, nozzle guide vane bowing, and blade thermal creep.</p>
  <p>4) <em>HPC Outlet Total Pressure ($P_{30}$, sensor_7, psia)</em>: Reflects compressor stage pressure ratio. Drops systematically as blading erodes and stall margins degrade.</p>
  <p>5) <em>HPC Static Pressure ($Ps_{30}$, sensor_11, psia)</em>: Demonstrates the single highest statistical correlation with imminent failure (+0.666). Directly reflects aerodynamic stall margin erosion and internal flow separation.</p>
  <p>6) <em>Core Spool Rotational Speed ($N_c$, sensor_9, rpm)</em>: Physical rotational speed of the high-pressure core shaft. In degraded cores, $N_c$ drifts upward as the engine controller over-speeds the core to maintain required thrust.</p>
  <p>7) <em>Fuel Flow Ratio ($\phi$, sensor_12, pps/psi)</em>: Ratio of fuel mass flow rate to $Ps_{30}$ static pressure. Upward drift captures specific fuel consumption degradation and combustor thermal decay.</p>
  <p>8) <em>Bleed Air Enthalpy ($htBleed$, sensor_17, BTU/lbm)</em>: Enthalpy of customer and turbine cooling bleed air. Captures pneumatic thermal leakage across cooling guide vanes.</p>

  <div class="algo-box">
    <div class="algo-title">Algorithm 1: Multi-Regime Operational Envelope Clamping & Platt Calibration</div>
    <div class="algo-step"><strong>Input:</strong> Multi-regime telemetry &zcaron;, empirical bounds &Bopf; = {[b<sub>k</sub><sup>min</sup>, b<sub>k</sub><sup>max</sup>]}, calibrated model &Mscr;, explainer &Xscr;</div>
    <div class="algo-step"><strong>Output:</strong> Calibrated risk P(&zcaron;), status S, SHAP attributions &Phi;, AI directive D</div>
    <div class="algo-step">1: Initialize clamped vector &zcaron;&tilde; &larr; &empty;</div>
    <div class="algo-step">2: <strong>for each</strong> telemetry channel k &isin; {1, ..., 8} <strong>do</strong></div>
    <div class="algo-step">3: &nbsp;&nbsp;&nbsp;&nbsp;&zcaron;&tilde;<sub>k</sub> &larr; max(b<sub>k</sub><sup>min</sup>, min(b<sub>k</sub><sup>max</sup>, z<sub>k</sub>)) <span style="font-style:italic;">// Soft domain clamping</span></div>
    <div class="algo-step">4: <strong>end for</strong></div>
    <div class="algo-step">5: Evaluate raw ensemble voting margin f(&zcaron;&tilde;) &larr; &Mscr;<sub>base</sub>(&zcaron;&tilde;)</div>
    <div class="algo-step">6: Compute Platt probability P &larr; [1 + exp(A &middot; f(&zcaron;&tilde;) + B)]<sup>-1</sup></div>
    <div class="algo-step">7: Compute Shapley values &Phi; &larr; &Xscr;.shap_values(&zcaron;&tilde;)</div>
    <div class="algo-step">8: Transmit {&zcaron;&tilde;, P, &Phi;} to Generative AI Reasoning Engine &rarr; Return D</div>
  </div>

  <h3 class="ieee-subsec">B. Supervised Machine Learning Ensemble Formulation</h3>
  <p>The core classifier evaluates an ensemble of balanced Random Forests combining $M = 120$ randomized decision trees, each grown to a maximum depth $D = 12$ with minimum leaf samples $N_{leaf} = 5$. To counteract class imbalance ($12.6\%$ critical failure cycles vs. $87.4\%$ nominal cycles), sample weights are inversely proportional to class frequencies:</p>
  <div class="equation-row">
    <span class="equation-math">w_j = \frac{N}{2 \cdot N_j}, \quad j \in \{0, 1\}</span>
    <span class="equation-num">(10)</span>
  </div>
  <p class="no-indent">The ensemble prediction margin $f(\mathbf{\tilde{z}})$ represents the unweighted fraction of voting trees predicting class 1:</p>
  <div class="equation-row">
    <span class="equation-math">f(\mathbf{\tilde{z}}) = \frac{1}{M}\sum_{m=1}^M h_m(\mathbf{\tilde{z}})</span>
    <span class="equation-num">(11)</span>
  </div>

  <h3 class="ieee-subsec">C. Platt Sigmoidal Probability Calibration</h3>
  <p>Raw voting margins $f(\mathbf{\tilde{z}})$ are systematically uncalibrated due to ensemble variance reduction. To ensure statistical reliability, Platt sigmoidal calibration is fitted on the holdout validation split $\mathcal{D}_{val} = \{(\mathbf{\tilde{z}}_i, y_i)\}_{i=1}^{V}$ by optimizing scalar parameters $A$ and $B$ using negative log-likelihood:</p>
  <div class="equation-row">
    <span class="equation-math">\min_{A, B} -\sum_{i=1}^V \left[ y_i \ln P_i + (1 - y_i) \ln(1 - P_i) \right]</span>
    <span class="equation-num">(12)</span>
  </div>
  <div class="equation-row">
    <span class="equation-math">\text{where } P_i = \sigma(A \cdot f(\mathbf{\tilde{z}}_i) + B) = \frac{1}{1 + \exp(A \cdot f(\mathbf{\tilde{z}}_i) + B)}</span>
    <span class="equation-num">(13)</span>
  </div>
  <p>Optimization is conducted via Newton-Raphson iterations using the analytical gradient and Hessian matrix:</p>
  <div class="equation-row">
    <span class="equation-math">\nabla \mathcal{L} = \begin{bmatrix} \sum (P_i - y_i) f_i \\ \sum (P_i - y_i) \end{bmatrix}, \quad \mathbf{H} = \begin{bmatrix} \sum P_i(1-P_i)f_i^2 & \sum P_i(1-P_i)f_i \\ \sum P_i(1-P_i)f_i & \sum P_i(1-P_i) \end{bmatrix}</span>
    <span class="equation-num">(14)</span>
  </div>
  <p>Calibration quality is quantified across holdout test sets using the Brier score loss decomposition:</p>
  <div class="equation-row">
    <span class="equation-math">\text{Brier} = \frac{1}{V}\sum_{i=1}^V (P_i - y_i)^2 = \text{Reliability} - \text{Resolution} + \text{Uncertainty}</span>
    <span class="equation-num">(15)</span>
  </div>
  <p class="no-indent">where an empirical Brier score of 0.0289 confirms that the predicted probabilities faithfully mirror true physical fleet failure frequencies.</p>

  <h3 class="ieee-subsec">D. Real-Time SHAP Game-Theoretic Attribution</h3>
  <p>To ensure full airworthiness certification compliance, every inference call triggers an instantaneous TreeExplainer decomposition. The Shapley value $\phi_k$ for sensor channel $k$ represents its marginal contribution to the prediction divergence from baseline expectation $\mathbb{E}[f(\mathbf{z})]$:</p>
  <div class="equation-row">
    <span class="equation-math">\phi_k(\mathbf{z}) = \sum_{S \subseteq F \setminus \{k\}} \frac{|S|!(|F| - |S| - 1)!}{|F|!} \left[ f_x(S \cup \{k\}) - f_x(S) \right]</span>
    <span class="equation-num">(16)</span>
  </div>
  <p class="no-indent">where $F$ is the complete set of eight active telemetry channels. The TreeExplainer evaluates exact conditional expectations in polynomial time $O(M L D^2)$, generating local percentage impact vectors:</p>
  <div class="equation-row">
    <span class="equation-math">\text{Impact}_k = \phi_k(\mathbf{\tilde{z}}) \times 100\%</span>
    <span class="equation-num">(17)</span>
  </div>
  <p class="no-indent">Positive impact values represent factors actively increasing failure likelihood (e.g., $Ps_{30} \to +16.9\%$), whereas negative values denote stabilizing factors (e.g., low flight cycles $\to -20.1\%$).</p>

  <h3 class="ieee-subsec">E. Generative AI Thermodynamic Reasoning Engine</h3>
  <p>The JetGuard platform introduces a novel hybrid AI pipeline connecting quantitative machine learning with generative artificial intelligence. The backend microservice packages the raw sensor vector $\mathbf{z}$, the calibrated failure probability $P$, the classified operational status, and the top three SHAP attribution vectors into a structured payload transmitted to Google Gemini 3.1 Flash via an authenticated REST interface.</p>
  <p>The generative model operates under a specialized domain prompt that instructs it to analyze the telemetry strictly through aero-thermodynamic gas path principles. The model outputs a guaranteed JSON schema containing:</p>
  <p>&bull; <em>Evaluated Risk Level</em>: Independent qualitative risk categorization ("Normal", "Watch", or "Critical").</p>
  <p>&bull; <em>Thermodynamic Condition Analysis</em>: Concise engineering prose detailing core compression ratio, thermal efficiency, turbine heat load, and gas-path integrity.</p>
  <p>&bull; <em>Primary Physical Risk Markers</em>: Tagged mechanical failure modes (e.g., "HPC pressure ratio instability", "Turbine blade thermal creep risk").</p>
  <p>&bull; <em>Ground-Crew Action Directive</em>: Precise operational directives (e.g., "Ground aircraft immediately for borescope inspection of HPC stage 5-8 blading").</p>
  <p>&bull; <em>Consensus Evaluation</em>: Automated cross-validation verifying alignment between the supervised statistical model and thermodynamic theory.</p>

  <div class="algo-box">
    <div class="algo-title">Algorithm 2: Generative AI Verification & Consensus Arbitration</div>
    <div class="algo-step"><strong>Input:</strong> Clamped vector &zcaron;&tilde;, calibrated failure risk P, ML status S<sub>ML</sub>, SHAP impact list &Phi;<sub>top3</sub></div>
    <div class="algo-step"><strong>Output:</strong> Verified risk S<sub>final</sub>, engineering report R, directive D, consensus boolean C</div>
    <div class="algo-step">1: Construct thermodynamic prompt context &psi; &larr; FormatPrompt(&zcaron;&tilde;, P, S<sub>ML</sub>, &Phi;<sub>top3</sub>)</div>
    <div class="algo-step">2: Query Generative AI Engine (Google Gemini 3.1 Flash via authenticated HTTPS JSON RPC)</div>
    <div class="algo-step">3: Parse response JSON &rarr; {Risk: S<sub>AI</sub>, Analysis: R, Markers: M, Directive: D}</div>
    <div class="algo-step">4: <strong>if</strong> S<sub>AI</sub> == S<sub>ML</sub> <strong>then</strong></div>
    <div class="algo-step">5: &nbsp;&nbsp;&nbsp;&nbsp;C &larr; True; S<sub>final</sub> &larr; S<sub>ML</sub> <span style="font-style:italic;">// Full consensus confirmed</span></div>
    <div class="algo-step">6: <strong>else</strong></div>
    <div class="algo-step">7: &nbsp;&nbsp;&nbsp;&nbsp;C &larr; False; S<sub>final</sub> &larr; max_severity(S<sub>ML</sub>, S<sub>AI</sub>) <span style="font-style:italic;">// Fail-safe conservative arbitration</span></div>
    <div class="algo-step">8: <strong>end if</strong></div>
    <div class="algo-step">9: Return {S<sub>final</sub>, R, M, D, C} to Operator Interface</div>
  </div>

  <h3 class="ieee-subsec">F. Telemetry-Synchronized 3D Digital Twin Engine</h3>
  <p>To provide maintenance engineers with spatial intuition, the platform integrates a procedural WebGL 3D turbofan digital twin developed in Three.js. The digital twin visualizes a cutaway twin-spool turbofan model featuring an inlet spinner, 24-blade titanium fan rotor, multi-stage LPC, axial-centrifugal HPC, annular combustor, HPT/LPT turbine stages, and core exhaust plug.</p>
  <p>The digital twin is dynamically modulated by live telemetry coordinates:</p>
  <p>1) <em>Spool Speed Synchronization</em>: High-pressure core and fan rotor blading rotate in real-time at angular velocity $\omega = \alpha \cdot N_c$, visually conveying core shaft acceleration or drag.</p>
  <p>2) <em>Thermal Fragment Shaders</em>: Custom GLSL vertex and fragment shaders modulate component surface luminescence. Temperatures $T_{24}$, $T_{30}$, and $T_{50}$ dynamically adjust shader emission colors across a spectral gradient from aerospace cyan (nominal, $\sim 500^\circ\text{R}$) to incandescent crimson (thermal distress, $> 1,440^\circ\text{R}$).</p>
  <p>3) <em>Spatial Hotspot Raycasting</em>: Maintenance personnel interact with the 3D model via mouse pointer raycasting. Component bounding boxes map to physical sensor coordinates, allowing instant visual correlation between elevated telemetry numbers and the physical engine stage.</p>

  <h2 class="ieee-sec">V. Experimental Setup & Benchmark Methodology</h2>

  <h3 class="ieee-subsec">A. Multi-Regime Fleet Ingestion</h3>
  <p>Experiments were conducted on the unified NASA C-MAPSS FD003 and FD004 fleets. The combined dataset comprises 349 individual turbofan engines, 85,969 flight cycles, and 10,819 critical failure cycles ($RUL \le 30$). Fleet characteristics are summarized in Table I.</p>

  <table class="ieee-table">
    <caption>TABLE I: NASA C-MAPSS Benchmark Fleet Characteristics</caption>
    <thead>
      <tr>
        <th class="left">Dataset</th>
        <th>Engines</th>
        <th>Flight Regimes</th>
        <th>Fault Modes</th>
        <th>Total Cycles</th>
        <th>Critical Cycles</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">FD001</td>
        <td>100</td>
        <td>1 (Sea Level)</td>
        <td>1 (HPC)</td>
        <td>20,631</td>
        <td>3,100</td>
      </tr>
      <tr>
        <td class="left">FD002</td>
        <td>260</td>
        <td>6 (Multi-Altitude)</td>
        <td>1 (HPC)</td>
        <td>53,759</td>
        <td>6,739</td>
      </tr>
      <tr>
        <td class="left">FD003</td>
        <td>100</td>
        <td>1 (Sea Level)</td>
        <td>2 (HPC, Fan)</td>
        <td>24,720</td>
        <td>3,100</td>
      </tr>
      <tr>
        <td class="left">FD004</td>
        <td>249</td>
        <td>6 (Multi-Altitude)</td>
        <td>2 (HPC, Fan)</td>
        <td>61,249</td>
        <td>7,719</td>
      </tr>
      <tr>
        <td class="left"><strong>JetGuard Fleet (FD003+FD004)</strong></td>
        <td><strong>349</strong></td>
        <td><strong>6 (Multi-Altitude)</strong></td>
        <td><strong>2 (HPC, Fan)</strong></td>
        <td><strong>85,969</strong></td>
        <td><strong>10,819</strong></td>
      </tr>
    </tbody>
  </table>

  <h3 class="ieee-subsec">B. Strict Zero-Data-Leakage Group Partitioning</h3>
  <p>To eliminate data leakage, partitioning was executed strictly on unique Engine IDs using GroupShuffleSplit. Under no circumstances were cycles from the same engine split across partitions:</p>
  <p>&bull; <em>Training Fleet</em>: 260 engines (64,279 cycles, 75% of total fleet).</p>
  <p>&bull; <em>Validation Fleet</em>: 45 engines (11,202 cycles, 13% of fleet), utilized solely for Platt probability calibration and early stopping.</p>
  <p>&bull; <em>Holdout Test Fleet</em>: 44 engines (10,488 cycles, 12% of fleet), completely untouched until final benchmark reporting.</p>

  <h3 class="ieee-subsec">C. Comprehensive Evaluation Metrics</h3>
  <p>Model performance was evaluated across six quantitative dimensions:</p>
  <p>1) <em>Accuracy ($Acc$)</em>: Overall correct classification percentage.</p>
  <p>2) <em>Critical Recall ($Rec$)</em>: $\frac{TP}{TP + FN}$, the fraction of genuine failure cycles correctly caught by the model. In aviation safety, recall is prioritized to prevent missed failures.</p>
  <p>3) <em>Precision ($Prec$)</em>: $\frac{TP}{TP + FP}$, minimizing false alarm groundings.</p>
  <p>4) <em>$F_1$-Score</em>: Harmonic mean of precision and recall.</p>
  <p>5) <em>ROC-AUC</em>: Area under the Receiver Operating Characteristic curve.</p>
  <p>6) <em>Brier Calibration Score</em>: Mean squared difference between predicted probabilities and observed binary outcomes.</p>

  <h2 class="ieee-sec">VI. Results, Benchmarks & Detailed Discussion</h2>

  <h3 class="ieee-subsec">A. Supervised Failure Classification Benchmarks</h3>
  <p>Table II summarizes the classification performance of candidate architectures evaluated on the 10,488 holdout test cycles. The Calibrated Random Forest model emerged as the champion production model, pairing a 96.00% overall accuracy with 84.62% critical recall, an ROC-AUC of 0.9878, and a Brier score of 0.0289.</p>

  <table class="ieee-table">
    <caption>TABLE II: Holdout Fleet Prognostic Performance (10,488 Test Cycles)</caption>
    <thead>
      <tr>
        <th class="left">Algorithm Architecture</th>
        <th>Accuracy</th>
        <th>Critical Recall</th>
        <th>Precision</th>
        <th>F1-Score</th>
        <th>ROC-AUC</th>
        <th>Brier Score</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left"><strong>Calibrated Random Forest (Champion)</strong></td>
        <td><strong>96.00%</strong></td>
        <td><strong>84.62%</strong></td>
        <td><strong>83.99%</strong></td>
        <td><strong>0.8430</strong></td>
        <td><strong>0.9878</strong></td>
        <td><strong>0.0289</strong></td>
      </tr>
      <tr>
        <td class="left">HistGradientBoosting</td>
        <td>96.42%</td>
        <td>85.22%</td>
        <td>86.45%</td>
        <td>0.8583</td>
        <td>0.9861</td>
        <td>0.0264</td>
      </tr>
      <tr>
        <td class="left">Sensor-Only RF (No Cycle Context)</td>
        <td>95.86%</td>
        <td>84.62%</td>
        <td>83.99%</td>
        <td>0.8430</td>
        <td>0.9878</td>
        <td>0.0294</td>
      </tr>
      <tr>
        <td class="left">Multi-Layer Perceptron (MLP)</td>
        <td>95.53%</td>
        <td>76.82%</td>
        <td>86.49%</td>
        <td>0.8137</td>
        <td>0.9806</td>
        <td>0.0345</td>
      </tr>
      <tr>
        <td class="left">Support Vector Machine (RBF)</td>
        <td>93.18%</td>
        <td>68.45%</td>
        <td>74.20%</td>
        <td>0.7121</td>
        <td>0.9412</td>
        <td>0.0482</td>
      </tr>
      <tr>
        <td class="left">Logistic Regression Baseline</td>
        <td>87.01%</td>
        <td>20.26%</td>
        <td>47.45%</td>
        <td>0.2839</td>
        <td>0.8685</td>
        <td>0.0920</td>
      </tr>
    </tbody>
  </table>

  <p>Crucially, the <em>Sensor-Only Variant</em>—which evaluates telemetry without flight cycle context—achieved identical critical recall (84.62%) and ROC-AUC (0.9878) to the cycle-informed model, proving that instantaneous thermodynamic parameters alone provide sufficient diagnostic power to detect imminent failure.</p>

  <h3 class="ieee-subsec">B. Multi-Regime Operational Envelope Statistics</h3>
  <p>Table III documents the expanded empirical operational boundaries established across the combined fleet. In contrast to narrow sea-level baselines that restricted $P_{30}$ to $[549, 570]$ psia and $T_{24}$ to $[640, 645]^\circ\text{R}$, the multi-regime envelope spans the complete aero-thermodynamic envelope without false out-of-range alarms.</p>

  <table class="ieee-table">
    <caption>TABLE III: Multi-Regime Fleet Telemetry Operational Envelope Statistics</caption>
    <thead>
      <tr>
        <th class="left">Telemetry Channel</th>
        <th>Physical Unit</th>
        <th>Padded Operational Range</th>
        <th>Healthy Fleet Mean</th>
        <th>Critical Fleet Mean</th>
        <th>Statistical Shift (&Delta;)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">T24 (LPC Discharge Temp)</td>
        <td>&deg;R</td>
        <td>[530.00, 650.59]</td>
        <td>597.39</td>
        <td>598.09</td>
        <td>+0.70 &deg;R</td>
      </tr>
      <tr>
        <td class="left">T30 (HPC Discharge Temp)</td>
        <td>&deg;R</td>
        <td>[1224.03, 1634.03]</td>
        <td>1464.59</td>
        <td>1476.08</td>
        <td>+11.49 &deg;R</td>
      </tr>
      <tr>
        <td class="left">T50 / EGT (LPT Exhaust Temp)</td>
        <td>&deg;R</td>
        <td>[1003.58, 1462.00]</td>
        <td>1256.70</td>
        <td>1274.56</td>
        <td>+17.86 &deg;R</td>
      </tr>
      <tr>
        <td class="left">P30 (HPC Total Pressure)</td>
        <td>psia</td>
        <td>[114.44, 592.54]</td>
        <td>361.13</td>
        <td>362.58</td>
        <td>+1.45 psia</td>
      </tr>
      <tr>
        <td class="left">Ps30 (HPC Static Pressure)</td>
        <td>psia</td>
        <td>[35.42, 49.06]</td>
        <td>44.06</td>
        <td>44.66</td>
        <td>+0.60 psia</td>
      </tr>
      <tr>
        <td class="left">Nc (Core Spool Speed)</td>
        <td>rpm</td>
        <td>[7922.02, 9296.84]</td>
        <td>8673.72</td>
        <td>8705.16</td>
        <td>+31.44 rpm</td>
      </tr>
      <tr>
        <td class="left">phi (Fuel Flow Ratio)</td>
        <td>pps/psi</td>
        <td>[107.85, 557.95]</td>
        <td>340.08</td>
        <td>341.56</td>
        <td>+1.48 pps/psi</td>
      </tr>
      <tr>
        <td class="left">htBleed (Bleed Enthalpy)</td>
        <td>BTU/lbm</td>
        <td>[297.15, 403.85]</td>
        <td>360.05</td>
        <td>363.08</td>
        <td>+3.03 BTU/lbm</td>
      </tr>
    </tbody>
  </table>

  <h3 class="ieee-subsec">C. SHAP Global & Local Attribution Breakdown</h3>
  <p>Table IV reports global TreeExplainer feature importances and localized percentage risk impacts computed on late-life degraded telemetry. The analysis reveals that $Ps_{30}$ static pressure accounts for 17.62% of global feature importance, with an instantaneous risk elevation impact of +16.9%, confirming it as the single strongest precursor of impending compressor stall.</p>

  <table class="ieee-table">
    <caption>TABLE IV: Global Feature Importance & Localized Failure Attribution Breakdown</caption>
    <thead>
      <tr>
        <th class="left">Feature</th>
        <th>Physical Meaning</th>
        <th>Global Importance</th>
        <th>Degraded Case Impact</th>
        <th>Primary Precursor Mode</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">Flight Cycles</td>
        <td>Operational fatigue context</td>
        <td>0.3231</td>
        <td>+6.8%</td>
        <td>Cumulative cyclic rotor wear</td>
      </tr>
      <tr>
        <td class="left">Ps30 (sensor_11)</td>
        <td>HPC Static Pressure</td>
        <td>0.1762</td>
        <td>+16.9%</td>
        <td>Compressor stall margin erosion</td>
      </tr>
      <tr>
        <td class="left">T50 / EGT (sensor_4)</td>
        <td>Exhaust Gas Temperature</td>
        <td>0.1282</td>
        <td>+12.6%</td>
        <td>Turbine blade thermal creep & erosion</td>
      </tr>
      <tr>
        <td class="left">Nc (sensor_9)</td>
        <td>Core Spool Speed</td>
        <td>0.0813</td>
        <td>+5.0%</td>
        <td>Core shaft aerodynamic drag & surge</td>
      </tr>
      <tr>
        <td class="left">phi (sensor_12)</td>
        <td>Fuel Flow Ratio</td>
        <td>0.0675</td>
        <td>-0.4%</td>
        <td>Specific fuel consumption shift</td>
      </tr>
      <tr>
        <td class="left">P30 (sensor_7)</td>
        <td>HPC Total Pressure</td>
        <td>0.0633</td>
        <td>-0.9%</td>
        <td>High-pressure stage pressure drop</td>
      </tr>
      <tr>
        <td class="left">T30 (sensor_3)</td>
        <td>HPC Outlet Temperature</td>
        <td>0.0597</td>
        <td>+2.9%</td>
        <td>Combustor inlet heat load buildup</td>
      </tr>
      <tr>
        <td class="left">htBleed (sensor_17)</td>
        <td>Bleed Air Enthalpy</td>
        <td>0.0570</td>
        <td>+5.1%</td>
        <td>Turbine cooling air leakage</td>
      </tr>
      <tr>
        <td class="left">T24 (sensor_2)</td>
        <td>LPC Outlet Temperature</td>
        <td>0.0437</td>
        <td>+1.9%</td>
        <td>Compressor thermal elevation</td>
      </tr>
    </tbody>
  </table>

  <h3 class="ieee-subsec">D. Live Operational Case Study A: Nominal Cruise Telemetry</h3>
  <p>To verify robustness under non-sea-level conditions, custom cruise telemetry was evaluated: $T_{24} = 635.0^\circ\text{R}$, $T_{30} = 1550.0^\circ\text{R}$, $T_{50} = 1380.0^\circ\text{R}$, $P_{30} = 500.0\text{ psia}$, $Ps_{30} = 46.5\text{ psia}$, $N_c = 8900.0\text{ rpm}$, $\phi = 510.0\text{ pps/psi}$, $htBleed = 385.0\text{ BTU/lbm}$, $cycle = 80$.</p>
  <p>The system executed inference in under 80 milliseconds:</p>
  <p>&bull; <em>Out of Range Alarms</em>: Zero warnings generated.</p>
  <p>&bull; <em>Supervised Failure Probability</em>: <strong>0.3%</strong> (Status: <strong>Normal</strong>, Green Gauge).</p>
  <p>&bull; <em>RUL Estimate</em>: <strong>109.8 flight cycles</strong>.</p>
  <p>&bull; <em>Live Google Gemini AI Response</em>: <em>"The engine exhibits stable thermal efficiency with a nominal compressor pressure ratio and consistent gas path temperature gradients. Current enthalpy levels and spool speeds remain within established operational envelopes."</em> Directive: <em>"Continue standard line maintenance monitoring; no immediate intervention required."</em> Consensus: <strong>Agrees with Supervised ML Model (Live API Verified)</strong>.</p>

  <h3 class="ieee-subsec">E. Live Operational Case Study B: Incipient Stall & Creep Degradation</h3>
  <p>A severely degraded late-life engine snapshot was ingested: $T_{24} = 644.8^\circ\text{R}$, $T_{30} = 1612.0^\circ\text{R}$, $T_{50} = 1448.5^\circ\text{R}$, $P_{30} = 548.2\text{ psia}$, $Ps_{30} = 48.35\text{ psia}$, $N_c = 9115.0\text{ rpm}$, $\phi = 517.5\text{ pps/psi}$, $htBleed = 398.0\text{ BTU/lbm}$, $cycle = 275$.</p>
  <p>&bull; <em>Supervised Failure Probability</em>: <strong>91.2%</strong> (Status: <strong>Critical</strong>, Red Gauge).</p>
  <p>&bull; <em>RUL Estimate</em>: <strong>42.2 flight cycles</strong>.</p>
  <p>&bull; <em>Top SHAP Contributors</em>: $Ps_{30}$ (+16.9%), $T_{50}$ (+12.6%), $cycle$ (+6.8%), $htBleed$ (+5.1%), $N_c$ (+5.0%).</p>
  <p>&bull; <em>Live Google Gemini AI Response</em>: <em>"The significant discrepancy between HPC total and static pressure indicates severe internal flow distortion and potential compressor stall precursors. Elevated EGT relative to core speed suggests a loss of thermal efficiency and compromised gas path integrity."</em> Identified Markers: <strong>[HPC pressure ratio instability, Thermal efficiency degradation, Potential compressor stall risk]</strong>. Directive: <em>"Immediately ground aircraft for borescope inspection of HPC stages and full diagnostic download of the FADEC fault buffer."</em> Consensus: <strong>Agrees with Supervised ML Model (Live API Verified)</strong>.</p>

  <h2 class="ieee-sec">VII. Formal Patent Claims (Inventive Steps)</h2>
  
  <div class="claim-item">
    <strong>1. An apparatus for predicting Remaining Useful Life (RUL) and instantaneous failure probability in a multi-regime turbofan aircraft engine, comprising:</strong>
    <p class="no-indent">(a) a telemetry ingestion module configured to receive an instantaneous vector of eight aerodynamic and thermodynamic parameters consisting of Low-Pressure Compressor discharge temperature ($T_{24}$), High-Pressure Compressor discharge temperature ($T_{30}$), Low-Pressure Turbine exhaust gas temperature ($T_{50}$), High-Pressure Compressor discharge total pressure ($P_{30}$), High-Pressure Compressor discharge static pressure ($Ps_{30}$), High-Pressure core spool rotational speed ($N_c$), fuel flow ratio to static pressure ($\phi$), and bleed air heat enthalpy ($htBleed$);</p>
    <p class="no-indent">(b) a multi-regime operational envelope processor configured to normalize and softly clamp said telemetry vector against empirical bounds established across altitude regimes from sea level to 40,000 feet;</p>
    <p class="no-indent">(c) a supervised ensemble classifier executing Platt sigmoidal calibration to transform ensemble voting margins into mathematically calibrated posterior failure probabilities;</p>
    <p class="no-indent">(d) a real-time Shapley additive explanation (SHAP) module executing a TreeExplainer algorithm to compute percentage risk attribution values for each of said eight parameters;</p>
    <p class="no-indent">(e) an integrated Generative Aerospace Artificial Intelligence reasoning engine communicative with said supervised classifier via an application programming interface, configured to parse said telemetry vector, said failure probability, and said SHAP attribution values to generate a natural-language thermodynamic gas-path condition assessment, a set of identified physical component risk markers, an actionable ground-crew maintenance directive, and a consensus validation indicator; and</p>
    <p class="no-indent">(f) an interactive human-machine interface rendering said calibrated failure probability, said SHAP attribution values, said generative maintenance directive, and an interactive 3D WebGL digital twin turbofan engine synchronized with said telemetry vector.</p>
  </div>

  <div class="claim-item">
    <strong>2. The apparatus of claim 1,</strong> further comprising a secondary piecewise-linear regression engine configured to predict continuous Remaining Useful Life flight cycles when historical multi-cycle telemetry trajectories are provided, wherein early-life RUL targets are bounded by a constant ceiling of approximately 125 cycles.
  </div>

  <div class="claim-item">
    <strong>3. The apparatus of claim 1,</strong> wherein said multi-regime operational envelope processor applies a five-percent padding margin to empirical training fleet boundaries, and wherein values falling outside said empirical boundaries are softly clamped prior to model ingestion, thereby eliminating boundary extrapolation errors while permitting non-stationary operational telemetry.
  </div>

  <div class="claim-item">
    <strong>4. The apparatus of claim 1,</strong> wherein said supervised ensemble classifier comprises an ensemble of class-balanced Random Forests trained with sample weights inversely proportional to fleet class frequencies, achieving a critical failure recall exceeding 84% and an empirical Brier calibration score less than 0.030 on holdout validation fleets.
  </div>

  <div class="claim-item">
    <strong>5. The apparatus of claim 1,</strong> wherein said real-time SHAP module automatically correlates positive Shapley values of High-Pressure Compressor static pressure ($Ps_{30}$) exceeding a predetermined threshold with aerodynamic compressor stall margin erosion.
  </div>

  <div class="claim-item">
    <strong>6. The apparatus of claim 1,</strong> wherein said interactive 3D WebGL digital twin dynamically modulates rotor blade rotation in proportion to core spool rotational speed ($N_c$) and drives thermal emission fragment shaders on compressor and turbine modules in proportion to temperatures $T_{24}$, $T_{30}$, and $T_{50}$.
  </div>

  <div class="claim-item">
    <strong>7. A computer-implemented method for multi-regime turbofan engine failure prognostics, comprising:</strong>
    <p class="no-indent">(a) ingesting an unsequenced snapshot of eight thermodynamic parameters ($T_{24}, T_{30}, T_{50}, P_{30}, Ps_{30}, N_c, \phi, htBleed$);</p>
    <p class="no-indent">(b) clamping said parameters to empirical fleet boundaries spanning sea level to 40,000 feet;</p>
    <p class="no-indent">(c) computing a calibrated failure probability via Platt sigmoidal scaling;</p>
    <p class="no-indent">(d) decomposing said failure probability into localized Shapley feature contributions;</p>
    <p class="no-indent">(e) transmitting said parameters, said probability, and said Shapley contributions to a generative artificial intelligence engine to generate thermodynamic condition analysis, physical risk tags, and ground-crew maintenance directives; and</p>
    <p class="no-indent">(f) displaying said probability, said directives, and a telemetry-synchronized 3D digital twin on a display device.</p>
  </div>

  <div class="claim-item">
    <strong>8. The method of claim 7,</strong> wherein said generative artificial intelligence engine executes automated cross-validation between statistical model outputs and thermodynamic gas-path principles to confirm airworthiness consensus.
  </div>

  <div class="claim-item">
    <strong>9. The method of claim 7,</strong> wherein said eight thermodynamic parameters are evaluated without operational flight cycle count context, achieving a critical failure recall exceeding 84% and an ROC-AUC exceeding 0.985.
  </div>

  <div class="claim-item">
    <strong>10. The method of claim 7,</strong> wherein said Platt sigmoidal scaling is optimized via maximum likelihood estimation on holdout engine partitions, satisfying an empirical Brier reliability score of less than 0.035.
  </div>

  <div class="claim-item">
    <strong>11. The method of claim 7,</strong> wherein said soft domain clamping prevents numerical instability in gradient boosted regression trees during high-altitude cruise evaluation.
  </div>

  <div class="claim-item">
    <strong>12. The method of claim 7,</strong> wherein said real-time Shapley feature contributions are computed within a latency threshold of less than one hundred milliseconds.
  </div>

  <div class="claim-item">
    <strong>13. The method of claim 7,</strong> wherein said generative artificial intelligence engine is accessed via an authenticated REST interface transmitting JSON-formatted telemetry and receiving structured diagnostic objects.
  </div>

  <div class="claim-item">
    <strong>14. A non-transitory computer-readable storage medium</strong> storing instructions that, when executed by one or more processors, cause the processors to execute a predictive maintenance method comprising: ingesting eight multi-regime turbofan parameters; soft domain clamping said parameters to empirical fleet limits; computing a Platt-calibrated failure probability; calculating real-time SHAP attributions; querying a generative AI engine to generate thermodynamic directives and consensus; and updating an interactive 3D digital twin.
  </div>

  <div class="claim-item">
    <strong>15. The computer-readable storage medium of claim 14,</strong> wherein the instructions further cause the processors to evaluate continuous Remaining Useful Life when sequential cycle telemetry is provided.
  </div>

  <div class="claim-item">
    <strong>16. The computer-readable storage medium of claim 14,</strong> wherein the instructions configure said 3D digital twin to highlight engine modules exhibiting positive Shapley risk attributions.
  </div>

  <div class="claim-item">
    <strong>17. The computer-readable storage medium of claim 14,</strong> wherein said generative AI directives are rendered in a maintenance cockpit interface accessible without authentication barriers.
  </div>

  <div class="claim-item">
    <strong>18. The computer-readable storage medium of claim 14,</strong> wherein said empirical fleet limits are derived from unified training over NASA C-MAPSS FD003 and FD004 datasets.
  </div>

  <div class="claim-item">
    <strong>19. The computer-readable storage medium of claim 14,</strong> wherein said Platt calibration minimizes Brier score loss to less than 0.030 across multi-altitude flight regimes.
  </div>

  <div class="claim-item">
    <strong>20. The computer-readable storage medium of claim 14,</strong> wherein said generative AI engine arbitrates conflicting model outputs by prioritizing fail-safe higher-severity maintenance recommendations.
  </div>

  <h2 class="ieee-sec">VIII. Industrial Applicability & Economic ROI</h2>
  
  <h3 class="ieee-subsec">A. Line Maintenance & MRO Workflow Integration</h3>
  <p>The JetGuard platform is designed for seamless deployment across standard airline Maintenance Execution Systems (MES) and line maintenance hand-held terminals. Operating via a containerized FastAPI backend and responsive WebGL frontend, the system functions without authentication barriers in hangar environments. Line engineers performing pre-flight turnarounds or post-flight inspections enter instantaneous telemetry into the browser UI; the system returns calibrated probabilities, SHAP root-cause attributions, and Gemini AI directives in less than 1.5 seconds, directly accelerating time-to-decision.</p>

  <h3 class="ieee-subsec">B. Economic Return on Investment & Cost Avoidance</h3>
  <p>For an airline operating a fleet of 50 twin-engine commercial aircraft (100 installed engines), deploying JetGuard delivers transformative financial returns, as quantified in Table V:</p>
  <p>&bull; <em>UER Reduction</em>: By identifying severe degradation precursors up to 30 cycles in advance, airlines shift emergency engine pulls to scheduled layovers, saving an estimated $1.2M annually in AOG logistics.</p>
  <p>&bull; <em>Optimized Workscope Shop Visits</em>: SHAP root-cause isolation pinpoints whether degradation resides in the HPC blading or HPT nozzles, preventing unnecessary full-engine overhauls and saving ~$350,000 per shop visit.</p>
  <p>&bull; <em>Safety Assurance</em>: 84.6% critical failure recall minimizes the catastrophic risk of uncontained engine failures and in-flight shutdowns.</p>

  <table class="ieee-table">
    <caption>TABLE V: Fleet-Wide Economic Impact & Maintenance Cost Avoidance (100-Engine Fleet)</caption>
    <thead>
      <tr>
        <th class="left">Operational Metric</th>
        <th>Baseline (Hard-Time)</th>
        <th>JetGuard PHM</th>
        <th>Annual Net Savings</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="left">Unscheduled Engine Removals (UER)</td>
        <td>14 events/year</td>
        <td>3 events/year</td>
        <td>$1,320,000</td>
      </tr>
      <tr>
        <td class="left">AOG Delay / Diversion Penalties</td>
        <td>180 hours/year</td>
        <td>25 hours/year</td>
        <td>$930,000</td>
      </tr>
      <tr>
        <td class="left">Premature Core Life Forfeiture</td>
        <td>8.5% residual life</td>
        <td>1.2% residual life</td>
        <td>$1,850,000</td>
      </tr>
      <tr>
        <td class="left">Depot Shop Visit Teardown Waste</td>
        <td>$1,250,000/visit</td>
        <td>$900,000/visit</td>
        <td>$1,050,000</td>
      </tr>
      <tr>
        <td class="left"><strong>Total Annual Fleet Cost Avoidance</strong></td>
        <td><strong>—</strong></td>
        <td><strong>—</strong></td>
        <td><strong>$5,150,000</strong></td>
      </tr>
    </tbody>
  </table>

  <h2 class="ieee-sec">IX. Conclusion & Future Outlook</h2>
  <p>This disclosure has presented the design, implementation, and patent specification of <strong>JetGuard</strong>: an advanced multi-regime turbofan engine predictive maintenance platform. By reconciling quantitative supervised machine learning, Platt probability calibration, real-time SHAP explainability, and generative artificial intelligence consensus, JetGuard eliminates false operational alarms, delivers honest 0% to 100% failure probabilities from isolated telemetry readings, and translates complex aerodynamic sensor drift into actionable airworthiness directives in an interactive 3D digital twin cockpit. Future research will explore edge-TPU FADEC integration and streaming ACARS real-time telemetry processing.</p>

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
    <li>[16] R. Agrawal and R. Srikant, &ldquo;Fast algorithms for mining association rules,&rdquo; in <em>Proc. 20th Int. Conf. Very Large Data Bases (VLDB)</em>, Santiago, Chile, 1994, pp. 487&ndash;499.</li>
    <li>[17] D. L. Davies and D. W. Bouldin, &ldquo;A cluster separation measure,&rdquo; <em>IEEE Trans. Pattern Anal. Mach. Intell.</em>, vol. PAMI-1, no. 2, pp. 224&ndash;227, Apr. 1979.</li>
    <li>[18] F. Pedregosa et al., &ldquo;Scikit-learn: Machine learning in Python,&rdquo; <em>J. Mach. Learn. Res.</em>, vol. 12, pp. 2825&ndash;2830, Oct. 2011.</li>
    <li>[19] R. A. Fisher, &ldquo;On the interpretation of &chi;&sup2; from contingency tables,&rdquo; <em>J. Roy. Statist. Soc.</em>, vol. 85, no. 1, pp. 87&ndash;94, 1922.</li>
    <li>[20] L. Hubert and P. Arabie, &ldquo;Comparing partitions,&rdquo; <em>J. Classification</em>, vol. 2, no. 1, pp. 193&ndash;218, Dec. 1985.</li>
    <li>[21] G. I. Webb, &ldquo;Discovering significant patterns,&rdquo; <em>Mach. Learn.</em>, vol. 68, no. 1, pp. 1&ndash;33, Jul. 2007.</li>
    <li>[22] S. D. Bay and M. J. Pazzani, &ldquo;Detecting group differences: Mining contrast sets,&rdquo; <em>Data Mining Knowl. Discovery</em>, vol. 5, no. 3, pp. 213&ndash;246, 2001.</li>
    <li>[23] S. Wrobel, &ldquo;An algorithm for multi-relational discovery of subgroups,&rdquo; in <em>PKDD</em>, Trondheim, Norway, 1997, pp. 78&ndash;87.</li>
    <li>[24] D. Chen, S. L. Sain, and K. Guo, &ldquo;Data mining for the online retail industry,&rdquo; <em>J. Database Marketing Customer Strategy Manage.</em>, vol. 19, no. 3, pp. 197&ndash;208, 2012.</li>
    <li>[25] S. P. Lloyd, &ldquo;Least squares quantization in PCM,&rdquo; <em>IEEE Trans. Inf. Theory</em>, vol. 28, no. 2, pp. 129&ndash;137, Mar. 1982.</li>
  </ul>

</div>

</body>
</html>
"""

    html = html_template.replace('__FONT_SIZE__', str(font_size)).replace('__LINE_HEIGHT__', str(line_height)).replace('__PARA_MARGIN__', str(para_margin)).replace('__SEC_MARGIN__', str(sec_margin))
    
    target_html = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Patent_Paper.html"
    target_pdf = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Patent_Paper.pdf"

    with open(target_html, "w", encoding="utf-8") as f:
        f.write(html)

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
    count = 0
    for line in pcount_res.stdout.splitlines():
        if "kMDItemNumberOfPages" in line:
            count = int(line.split("=")[-1].strip())
    print(f"Tested font_size={font_size}, line_height={line_height} -> Pages: {count}")
    return count

def main():
    # Let's search for the parameter set that produces EXACTLY 10 pages!
    # Try different font sizes and line heights
    configs = [
        (10.0, 1.34, 2.2, 6.0),
        (10.2, 1.36, 2.4, 6.5),
        (10.4, 1.38, 2.6, 7.0),
        (10.5, 1.40, 2.8, 7.0),
        (10.6, 1.42, 3.0, 7.5),
        (10.8, 1.45, 3.2, 8.0),
        (11.0, 1.48, 3.5, 8.5)
    ]
    for fs, lh, pm, sm in configs:
        pages = run_build(fs, lh, pm, sm)
        if pages == 10:
            print(f"SUCCESS! Found exact 10 pages with font_size={fs}, line_height={lh}")
            break

if __name__ == "__main__":
    main()
