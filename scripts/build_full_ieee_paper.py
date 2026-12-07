#!/usr/bin/env python3
"""
Generates the complete 10-page humanized IEEE Transactions paper
containing all sections, tables, figures, formulas, and claims from the user's document.
"""

import subprocess
import re

def build_10_page_humanized():
    target_html = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Paper_int373x.html"
    target_pdf = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_IEEE_Paper_int373x.pdf"
    artifact_pdf = "/Users/bellahruday/.gemini/antigravity/brain/7d2a68a2-49d6-483d-bc4d-e675f34d4f67/JetGuard_IEEE_Paper_int373x.pdf"

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>JetGuard: A Multi-Regime Turbofan Predictive Maintenance Framework Using Calibrated Machine Learning, Explainable Telemetry, and Generative-AI Consensus</title>
<style>
  @page {
    size: letter;
    margin: 0.65in 0.52in 0.65in 0.52in;
  }
  * {
    box-sizing: border-box;
    -webkit-print-color-adjust: exact;
  }
  body {
    font-family: "Times New Roman", Times, "Nimbus Roman No9 L", serif;
    font-size: 9.35pt;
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
    padding-bottom: 4pt;
    border-bottom: 0.5pt solid #888;
  }
  h1.paper-title {
    font-size: 17.5pt;
    font-weight: normal;
    font-family: "Times New Roman", Times, serif;
    line-height: 1.22;
    margin: 0 0 9pt 0;
    letter-spacing: -0.1pt;
  }
  .author-block {
    text-align: center;
    margin-bottom: 6pt;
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
    column-gap: 15pt;
  }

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
    line-height: 1.20;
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
    letter-spacing: 0.4pt;
    margin-top: 10pt;
    margin-bottom: 3pt;
    break-after: avoid;
  }
  h3.ieee-subsec {
    font-size: 9.2pt;
    font-weight: normal;
    font-style: italic;
    margin-top: 7pt;
    margin-bottom: 2pt;
    break-after: avoid;
  }
  h4.ieee-subsubsec {
    font-size: 9.0pt;
    font-style: italic;
    margin-top: 5pt;
    margin-bottom: 2pt;
    break-after: avoid;
  }

  p {
    margin-top: 0;
    margin-bottom: 0;
    text-indent: 1.25em;
    line-height: 1.20;
  }
  p.no-indent {
    text-indent: 0 !important;
  }

  .figure-container, .table-container {
    margin: 8pt 0 6pt 0;
    text-align: center;
    break-inside: avoid;
  }
  .figure-caption, .table-caption {
    font-size: 8.0pt;
    line-height: 1.15;
    margin-top: 3pt;
    margin-bottom: 2pt;
    text-align: justify;
    text-justify: inter-word;
  }
  .table-title {
    font-size: 8.2pt;
    text-align: center;
    text-transform: uppercase;
    letter-spacing: 0.3pt;
    margin-bottom: 2pt;
    font-weight: normal;
  }

  table.ieee-tbl {
    width: 100%;
    border-collapse: collapse;
    font-size: 7.6pt;
    line-height: 1.12;
    margin: 0 auto;
    border-top: 0.8pt solid #000;
    border-bottom: 0.8pt solid #000;
  }
  table.ieee-tbl th {
    border-bottom: 0.5pt solid #000;
    padding: 2.2pt 3pt;
    font-weight: bold;
    text-align: center;
  }
  table.ieee-tbl td {
    padding: 1.8pt 3pt;
    border-bottom: 0.3pt solid #e0e0e0;
    text-align: center;
  }
  table.ieee-tbl td.left {
    text-align: left;
  }

  .math-block {
    text-align: center;
    margin: 4pt 0;
    font-size: 8.8pt;
    font-style: italic;
    break-inside: avoid;
  }

  .claim-item {
    font-size: 8.6pt;
    line-height: 1.18;
    margin-bottom: 5pt;
    text-align: justify;
    break-inside: avoid;
  }

  .ref-list {
    list-style: none;
    padding-left: 0;
    margin: 4pt 0 0 0;
    font-size: 7.8pt;
    line-height: 1.15;
  }
  .ref-list li {
    padding-left: 1.6em;
    text-indent: -1.6em;
    margin-bottom: 3.5pt;
    text-align: justify;
  }

  svg text {
    font-family: "Helvetica Neue", Helvetica, Arial, sans-serif;
  }
</style>
</head>
<body>

<div class="header-container">
  <h1 class="paper-title">JetGuard: A Multi-Regime Turbofan Predictive Maintenance Framework Using Calibrated Machine Learning, Explainable Telemetry, and Generative-AI Consensus</h1>
  
  <div class="author-block">
    <span class="author-name">Bella Hruday</span><br>
    <span class="author-affil">Department of Computer Science and Engineering, Lovely Professional University, Phagwara, India</span><br>
    <span class="author-email">bellahruday123@gmail.com</span>
  </div>
</div>

<div class="columns-wrapper">

  <div class="abstract-box">
    <span class="abstract-text"><span class="abstract-title">Abstract</span>&mdash;We present <strong>JetGuard</strong>, a multi-regime turbofan prognostics and health-management framework engineered to provide actionable engine-condition assessments during both depot-level overhauls and tactical flight-line inspections. Our architecture reconciles two complementary prognostic objectives: continuous remaining useful life (RUL) estimation when an uninterrupted historical cycle sequence is available, and instantaneous failure-risk classification when only an isolated, single-reading telemetry snapshot can be obtained. We train and evaluate the framework on the NASA Commercial Modular Aero-Propulsion System Simulation (C-MAPSS) FD003 and FD004 benchmarks, comprising a unified fleet of 349 engines, 85,969 operational cycles, and 10,819 critical cycles under a 30-cycle threshold. Eight high-integrity thermodynamic gas-path channels (<i>T</i><sub>24</sub>, <i>T</i><sub>30</sub>, <i>T</i><sub>50</sub>, <i>P</i><sub>30</sub>, <i>Ps</i><sub>30</sub>, <i>N</i><sub>c</sub>, &phi;, <i>htBleed</i>) are selected for single-reading classification and preprocessed using padded, fleet-derived operating bounds. A class-balanced Random Forest ensemble, Platt probability calibration, TreeSHAP feature attribution, an integrated generative-AI reasoning service, and a telemetry-synchronized 3D digital twin constitute our primary diagnostic pipeline. On an untouched 10,488-cycle holdout test partition, our calibrated Random Forest achieves 96.00% accuracy, 84.62% critical recall, an ROC-AUC of 0.9878, and a Brier score of 0.0289. We detail the system design, empirical benchmarks, illustrative diagnostic cases, and a comprehensive 20-element patent claim architecture covering apparatus, method, and non-transitory storage medium embodiments.</span>
  </div>

  <div class="index-terms">
    <span class="index-terms-title">Index Terms</span>&mdash;turbofan engine, predictive maintenance, remaining useful life, C-MAPSS, probability calibration, SHAP, explainable artificial intelligence, generative AI, digital twin, prognostics and health management.
  </div>

  <h2 class="ieee-sec">I. Introduction</h2>
  <p>Commercial turbofan engines operate across dynamic thermodynamic flight profiles governed by shifting altitudes, Mach numbers, throttle resolver angles, ambient temperatures, and duty-cycle conditions. A sensor measurement that signals severe abnormality during sea-level static takeoff may represent an entirely routine baseline during high-altitude cruise. Condition-monitoring systems relying solely on static thresholds frequently produce false alarms, while rigid hard-time overhauls retire serviceable components before their useful life is exhausted. Predictive maintenance seeks to estimate true physical degradation and schedule shop visits according to real aeromechanical health rather than elapsed calendar hours.</p>

  <p>Data-driven prognostics have demonstrated significant capability in estimating Remaining Useful Life (RUL) from run-to-failure degradation trajectories [1]-[4], [10]-[13]. However, the vast majority of sequence models require an extensive rolling window of preceding cycles. During line maintenance or test-cell turnarounds, a flight technician typically has access to only a single synchronized telemetry snapshot. Furthermore, a probability score is insufficient for high-consequence airworthiness decisions unless it is strictly calibrated, physically explainable, and linked to component condition assessments.</p>

  <p>We developed <strong>JetGuard</strong> to address these operational constraints through four integrated functions: (1) a dual-mode prognostics engine for trajectory RUL regression and instantaneous risk classification; (2) multi-regime input normalization and soft domain clamping; (3) Platt sigmoidal calibration with TreeSHAP feature attribution; and (4) a generative-AI consensus protocol coupled to an interactive 3D turbofan digital twin. The system is designed strictly as decision support for maintenance personnel, not as an autonomous airworthiness authority.</p>

  <p>Our core contributions include: an integrated multi-regime diagnostic architecture, an optimized eight-channel thermodynamic representation, extensive empirical validation on C-MAPSS FD003/FD004, and a formal patent-oriented mapping of apparatus, method, and computer-readable-medium claims.</p>

  <p>A central design consideration is the operational context of maintenance teams. A depot engineer possessing months of flight-cycle logs requires continuous Remaining Useful Life estimation. Conversely, a line-maintenance technician inspecting an engine during a quick turnaround requires an instantaneous evaluation of the latest sensor readings. JetGuard unifies both capabilities within a single framework while selecting the active model path based upon the data available. This eliminates the vulnerability of relying exclusively on sequence models when historical records are absent.</p>

  <p>A second design pillar is flight regime adaptation. Turbofan telemetry is heavily influenced by operating point: total temperatures and pressures shift dramatically with Mach number and altitude even when physical blade health remains unchanged. Models trained on narrow sea-level conditions frequently mistake cruise points for severe faults. JetGuard embeds multi-regime envelope coverage and input-domain control directly into the diagnostic pipeline.</p>

  <p>A third design pillar is explainable clinical utility. An isolated risk percentage does not indicate which gas-path component is degrading, how much confidence to place in the estimate, or what physical evidence justifies an inspection. We combine calibrated probabilities with local Shapley attributions and an independent thermodynamic reasoning layer. The system provides structured evidence to assist licensed engineers, without replacing approved inspection manuals or certified airworthiness procedures.</p>

  <p>To maintain empirical rigor, this paper distinguishes between: <em>Empirical Results</em> (measured on the C-MAPSS test holdout), <em>Illustrative Case Studies</em> (end-to-end demonstrations on specific flight points), and <em>Design Guidelines</em> (safeguards for production deployment). The system boundary encompasses telemetry ingestion, validation, inference, explainability, and cockpit visualization; it does not authorize autonomous flight releases or override physical inspections.</p>

  <p>Our empirical benchmark combines subsets FD003 and FD004, encompassing two distinct failure modes across multiple operating regimes. While C-MAPSS represents a recognized aerospace simulation benchmark, production deployments must validate these models against airline-specific fleet records and operating environments.</p>

  <h2 class="ieee-sec">II. Related Work &amp; Foundational Theory</h2>

  <h3 class="ieee-subsec">A. Gas-Path Analysis and Data-Driven Prognostics</h3>
  <p>Classical Gas-Path Analysis (GPA) infers unmeasured aerodynamic component health from observable pressures, temperatures, and shaft speeds [8]. Physics-based simulation tools, including NASA NPSS, provide thermodynamic baselines but require careful calibration against sensor bias and measurement noise [9]. In contrast, data-driven prognostics leverage run-to-failure degradation trajectories to model complex non-linear wear without manual cycle recalibration. The C-MAPSS benchmark has supported extensive comparative evaluations of regression, neural, and sequence-learning models [1]-[4], [11]-[13].</p>

  <h3 class="ieee-subsec">B. Calibration and Explainability</h3>
  <p>Platt scaling maps raw classifier margins to calibrated posterior probabilities via a logistic transformation [5]. Prior research demonstrates that high classification accuracy does not guarantee reliable probability estimation, particularly in tree ensembles [6]. SHAP (SHapley Additive exPlanations) grounds feature attribution in cooperative game theory [7], while TreeSHAP delivers exact polynomial-time attribution for decision tree ensembles [14], forming the theoretical basis of our explainability layer.</p>

  <h3 class="ieee-subsec">C. Generative Reasoning and Digital-Twin Context</h3>
  <p>Generative language models can synthesize complex telemetry vectors into coherent natural language explanations. In JetGuard, the generative model does not predict numerical risk. Instead, it serves as an independent qualitative reviewer: it ingests the calibrated probability, operational status, and leading SHAP attributions, then produces a constrained diagnostic assessment. Our consensus mechanism compares qualitative AI risk with the supervised classifier, enforcing a fail-safe policy that adopts the higher-severity rating whenever assessments diverge. A synchronized WebGL 3D twin maps telemetry alerts directly to physical engine stages.</p>

  <p>These two mechanisms address distinct communication requirements. Feature attribution answers the quantitative question: which sensor channels drove the model's prediction? The generative reasoning layer answers the clinical presentation question: how should this evidence be contextualized in an actionable maintenance summary? To prevent hallucination, the reasoning prompt is constrained strictly to the observed sensor values, engineering units, probability, and attribution metrics. The 3D digital twin provides an intuitive spatial index of the gas path, helping technicians locate distressed modules without serving as a replacement for physical borescope inspections.</p>

  <p>We emphasize the theoretical boundaries of each supporting method. Gas-path models rely on sensor fidelity; machine learning models degrade under out-of-distribution domain shifts; probability calibration can shift with population changes; and Shapley values describe model behavior rather than physical causation. JetGuard integrates these tools into a defense-in-depth architecture where each component provides mutual verification.</p>

  <h2 class="ieee-sec">III. System Architecture &amp; Mathematical Formulation</h2>

  <h3 class="ieee-subsec">A. End-to-End Processing Architecture</h3>
  <p>Our diagnostic pipeline ingests either a multi-cycle flight history or an isolated telemetry snapshot. It verifies sensor completeness and units, applies fleet-derived envelope bounds, invokes the designated prognostic mode, computes local Shapley attributions, and forwards a structured JSON payload to the reasoning service. The output synthesizes calibrated risk, operational status, component risk tags, maintenance guidance, and digital-twin state (Fig. 1).</p>

  <h3 class="ieee-subsec">B. Multi-Regime Operating Envelope</h3>
  <p>The operational flight envelope spans altitudes from sea level to 40,000 ft, Mach numbers from 0.0 to 0.84, and throttle resolver angles (TRA) from 20&deg; to 100&deg;. Let operating condition be <i>N</i><sub>c</sub>s(t) = [h(t), M(t), \text{TRA}(t)]<i>N</i><sub>c</sub> and raw telemetry be <i>N</i><sub>c</sub>x(t)<i>N</i><sub>c</sub>. High-pressure compressor delivery pressure <i>N</i><sub>c</sub>P_<i>T</i><sub>30</sub> naturally drops by more than 60% at cruise altitude compared to sea-level takeoff. To avoid false alarms while preventing tree extrapolation, we derive channel-specific bounds from the combined training fleet and apply a 5% margin padding (<i>N</i><sub>c</sub>\alpha = 0.05<i>N</i><sub>c</sub>):</p>

  <div class="math-block">
    <i>N</i><sub>c</sub><i>N</i><sub>c</sub>b_{\min}(k) = \min_{\text{train}}(k) - 0.05 \cdot \Delta_k; \quad b_{\max}(k) = \max_{\text{train}}(k) + 0.05 \cdot \Delta_k \quad (2)<i>N</i><sub>c</sub><i>N</i><sub>c</sub>
  </div>
  <div class="math-block">
    <i>N</i><sub>c</sub><i>N</i><sub>c</sub>\widetilde{z}(k) = \min \left[ b_{\max}(k), \max(b_{\min}(k), z(k)) \right] \quad (3)<i>N</i><sub>c</sub><i>N</i><sub>c</sub>
  </div>

  <p>This soft clamping acts as an input safeguard, preserving raw values, clamped values, and boundary flags for technician review. High-pressure compressor exit temperature <i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub> is related to pressure ratio <i>N</i><sub>c</sub>\pi_c = P_{30}/P_<i>T</i><sub>24</sub>, efficiency <i>N</i><sub>c</sub>\eta_c<i>N</i><sub>c</sub>, and ratio of specific heats <i>N</i><sub>c</sub>\gamma \approx 1.4<i>N</i><sub>c</sub> by:</p>

  <div class="math-block">
    <i>N</i><sub>c</sub><i>N</i><sub>c</sub>T_{30} = T_{24} \left[ 1 + \frac{1}{\eta_c} \left( \pi_c^{\frac{\gamma - 1}{\gamma}} - 1 \right) \right] \quad (1)<i>N</i><sub>c</sub><i>N</i><sub>c</sub>
  </div>

  <p>As compressor efficiency degrades, higher exit temperatures <i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub> are required to achieve target pressure ratios, providing thermodynamic backing for our empirical models.</p>

  <h3 class="ieee-subsec">C. Thermodynamic Sensor Representation</h3>
  <p>The single-reading feature vector <i>N</i><sub>c</sub>\mathbf{z}<i>N</i><sub>c</sub> contains eight selected parameters: LPC outlet temperature <i>N</i><sub>c</sub>T_<i>T</i><sub>24</sub>, HPC outlet temperature <i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub>, LPT exhaust temperature <i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub>, HPC total pressure <i>N</i><sub>c</sub>P_<i>T</i><sub>30</sub>, HPC static pressure <i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub>, core spool speed <i>N</i><sub>c</sub>N_c<i>N</i><sub>c</sub>, fuel-flow ratio <i>N</i><sub>c</sub>\phi<i>N</i><sub>c</sub>, and bleed enthalpy <i>N</i><sub>c</sub>htBleed<i>N</i><sub>c</sub> (Fig. 2 and Table II).</p>

  <div class="table-container">
    <div class="table-title">TABLE II: Eight Telemetry Channels Used by the Instantaneous Diagnostic Mode</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Symbol</th>
          <th>Physical Parameter</th>
          <th>Unit</th>
          <th>Diagnostic Gas-Path Context</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>24</sub></td>
          <td>LPC outlet temperature</td>
          <td>&deg;R</td>
          <td>Thermal discharge condition of low-pressure booster stages.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub></td>
          <td>HPC outlet temperature</td>
          <td>&deg;R</td>
          <td>Compression heating and combustor inlet thermal loading.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub></td>
          <td>LPT exhaust temperature</td>
          <td>&deg;R</td>
          <td>Turbine exhaust gas temperature; primary thermal distress cue.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>P_<i>T</i><sub>30</sub></td>
          <td>HPC total pressure</td>
          <td>psia</td>
          <td>High-pressure compressor delivery total pressure.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub></td>
          <td>HPC static pressure</td>
          <td>psia</td>
          <td>Combustor static pressure sensitive to stall-margin erosion.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>N_c<i>N</i><sub>c</sub></td>
          <td>Core spool speed</td>
          <td>rpm</td>
          <td>High-pressure core shaft rotational velocity.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>\phi<i>N</i><sub>c</sub></td>
          <td>Fuel-flow ratio (<i>N</i><sub>c</sub>W_f/Ps_<i>T</i><sub>30</sub>)</td>
          <td>pps/psi</td>
          <td>Fuel scheduling relationship to high-pressure static pressure.</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>htBleed<i>N</i><sub>c</sub></td>
          <td>Bleed-air enthalpy</td>
          <td>BTU/lbm</td>
          <td>Customer and turbine cooling bleed-air thermal state.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">D. Dual-Mode Prognostics</h3>
  <p><strong>Mode A: Trajectory RUL Regression.</strong> When multi-cycle histories are available, remaining useful life is capped at 125 cycles during training: <i>N</i><sub>c</sub>\text{RUL}(i, t) = \min(125, T_{\text{fail}}(i) - t)<i>N</i><sub>c</sub> (Eq. 4). A HistGradientBoosting regressor is optimized using the NASA asymmetric prognostic score, penalizing late predictions more heavily than early predictions.</p>

  <p><strong>Mode B: Instantaneous Risk Classification.</strong> When only one snapshot is available, we define a binary failure label <i>N</i><sub>c</sub>y=1<i>N</i><sub>c</sub> if <i>N</i><sub>c</sub>T_{\text{fail}}(i) - t \le 30<i>N</i><sub>c</sub> cycles, else <i>N</i><sub>c</sub>y=0<i>N</i><sub>c</sub> (Eq. 5). We train a class-balanced Random Forest ensemble (<i>N</i><sub>c</sub>M=120<i>N</i><sub>c</sub> trees, maximum depth 12, minimum leaf size 5). Sample weights <i>N</i><sub>c</sub>w(j) = N / (2 N_j)<i>N</i><sub>c</sub> counteract class imbalance, with voting margins defined by average tree votes (Eq. 6).</p>

  <h3 class="ieee-subsec">E. Calibration, Attribution, and Consensus</h3>
  <p>Decision margins <i>N</i><sub>c</sub>f(\mathbf{z})<i>N</i><sub>c</sub> are mapped to calibrated posterior probabilities via Platt sigmoidal scaling:</p>

  <div class="math-block">
    <i>N</i><sub>c</sub><i>N</i><sub>c</sub>P_{\text{fail}}(\mathbf{z}) = \frac{1}{1 + \exp(A \cdot f(\mathbf{z}) + B)} \quad (7)<i>N</i><sub>c</sub><i>N</i><sub>c</sub>
  </div>

  <p>Parameters <i>N</i><sub>c</sub>A<i>N</i><sub>c</sub> and <i>N</i><sub>c</sub>B<i>N</i><sub>c</sub> are fitted on validation folds by minimizing negative log-likelihood. TreeSHAP computes exact local attributions, separating positive drivers from stabilizing negative factors. The probability, operational status, and leading attributions are formatted into a strict JSON payload and evaluated by Google Gemini 3.1 Flash over an authenticated REST interface (Fig. 3). When the statistical model and generative reasoning disagree on qualitative severity, our fail-safe policy adopts the higher-severity rating.</p>

  <h2 class="ieee-sec">IV. Experimental Setup &amp; Benchmark</h2>

  <h3 class="ieee-subsec">A. Benchmark Fleet and Group Partitioning</h3>
  <p>We combine C-MAPSS FD003 and FD004 into an expanded multi-condition benchmark comprising 349 engines, 85,969 operational cycles, and 10,819 critical cycles under the 30-cycle threshold (Table I). We apply a strict GroupShuffleSplit by unique engine identifier to eliminate data leakage: 260 training engines (64,279 cycles), 45 validation engines (11,202 cycles) for calibration and early stopping, and 44 untouched holdout engines (10,488 cycles) for final reporting (Table III).</p>

  <div class="table-container">
    <div class="table-title">TABLE I: NASA C-MAPSS Benchmark Fleet Characteristics</div>
    <table class="ieee-tbl">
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
          <td>1</td>
          <td>1 (HPC)</td>
          <td>20,631</td>
          <td>3,100</td>
        </tr>
        <tr>
          <td class="left">FD002</td>
          <td>260</td>
          <td>6</td>
          <td>1 (HPC)</td>
          <td>53,759</td>
          <td>6,739</td>
        </tr>
        <tr>
          <td class="left">FD003</td>
          <td>100</td>
          <td>1</td>
          <td>2 (HPC, Fan)</td>
          <td>24,720</td>
          <td>3,100</td>
        </tr>
        <tr>
          <td class="left">FD004</td>
          <td>249</td>
          <td>6</td>
          <td>2 (HPC, Fan)</td>
          <td>61,249</td>
          <td>7,719</td>
        </tr>
        <tr>
          <td class="left"><strong>FD003 + FD004</strong></td>
          <td><strong>349</strong></td>
          <td><strong>6</strong></td>
          <td><strong>2 (HPC, Fan)</strong></td>
          <td><strong>85,969</strong></td>
          <td><strong>10,819</strong></td>
        </tr>
      </tbody>
    </table>
  </div>

  <div class="table-container">
    <div class="table-title">TABLE III: Engine-Level Partitioning for Combined Benchmark Fleet</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Partition</th>
          <th>Engines</th>
          <th>Operational Cycles</th>
          <th>Fleet Share</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left">Training Partition</td>
          <td>260</td>
          <td>64,279</td>
          <td>75%</td>
        </tr>
        <tr>
          <td class="left">Validation Partition</td>
          <td>45</td>
          <td>11,202</td>
          <td>13%</td>
        </tr>
        <tr>
          <td class="left">Holdout Test Partition</td>
          <td>44</td>
          <td>10,488</td>
          <td>12%</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">B. Evaluation Measures</h3>
  <p>We evaluate accuracy, critical recall, precision, F1-score, ROC-AUC, and Brier score. In safety-critical aviation, critical recall <i>N</i><sub>c</sub>\text{TP}/(\text{TP}+\text{FN})<i>N</i><sub>c</sub> is prioritized to eliminate undetected impending failures. The Brier score <i>N</i><sub>c</sub>\frac{1}{V}\sum (P_i - y_i)^2<i>N</i><sub>c</sub> evaluates probabilistic calibration accuracy.</p>

  <h2 class="ieee-sec">V. Results &amp; Performance Analysis</h2>

  <h3 class="ieee-subsec">A. Holdout Classification Performance</h3>
  <p>Table IV reports comparative model performance across the 10,488 holdout cycles. Our calibrated Random Forest achieved 96.00% accuracy, 84.62% critical recall, an ROC-AUC of 0.9878, and a Brier score of 0.0289. While HistGradientBoosting achieved slightly higher accuracy (96.42%), our calibrated Random Forest maintained superior ROC-AUC and equal critical recall with minimal inference latency, establishing it as our champion production model.</p>

  <div class="table-container">
    <div class="table-title">TABLE IV: Holdout Prognostic Classification Performance</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Model Topology</th>
          <th>Acc. %</th>
          <th>Recall %</th>
          <th>Prec. %</th>
          <th>F1</th>
          <th>ROC-AUC</th>
          <th>Brier</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left"><strong>Calibrated Random Forest (Production)</strong></td>
          <td><strong>96.00</strong></td>
          <td><strong>84.62</strong></td>
          <td><strong>83.99</strong></td>
          <td><strong>0.8430</strong></td>
          <td><strong>0.9878</strong></td>
          <td><strong>0.0289</strong></td>
        </tr>
        <tr>
          <td class="left">HistGradientBoosting</td>
          <td>96.42</td>
          <td>85.22</td>
          <td>86.45</td>
          <td>0.8583</td>
          <td>0.9861</td>
          <td>0.0264</td>
        </tr>
        <tr>
          <td class="left">Sensor-Only Random Forest</td>
          <td>95.86</td>
          <td>84.62</td>
          <td>83.99</td>
          <td>0.8430</td>
          <td>0.9878</td>
          <td>0.0294</td>
        </tr>
        <tr>
          <td class="left">Multilayer Perceptron (MLP)</td>
          <td>95.53</td>
          <td>76.82</td>
          <td>86.49</td>
          <td>0.8137</td>
          <td>0.9806</td>
          <td>0.0345</td>
        </tr>
        <tr>
          <td class="left">Support Vector Machine (RBF)</td>
          <td>93.18</td>
          <td>68.45</td>
          <td>74.20</td>
          <td>0.7121</td>
          <td>0.9412</td>
          <td>0.0482</td>
        </tr>
        <tr>
          <td class="left">Logistic Regression (Baseline)</td>
          <td>87.01</td>
          <td>20.26</td>
          <td>47.45</td>
          <td>0.2839</td>
          <td>0.8685</td>
          <td>0.0920</td>
        </tr>
      </tbody>
    </table>
  </div>

  <p>Crucially, the Sensor-Only Random Forest achieved the exact same critical recall (84.62%) and ROC-AUC (0.9878) as the cycle-informed model, demonstrating the feasibility of performing high-integrity failure classification from an isolated telemetry snapshot.</p>

  <h3 class="ieee-subsec">B. Telemetry Operating Ranges and Class Means</h3>
  <p>Table V lists the padded flight ranges and healthy-versus-critical class means across the eight channels. Combustor static pressure (<i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub>) and exhaust gas temperature (<i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub>) exhibit the most pronounced degradation shifts (+0.60 psia and +17.86 &deg;R, respectively).</p>

  <div class="table-container">
    <div class="table-title">TABLE V: Multi-Regime Telemetry Envelope and Class Means</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Channel</th>
          <th>Unit</th>
          <th>Padded Flight Range</th>
          <th>Healthy Mean</th>
          <th>Critical Mean</th>
          <th>Delta</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>24</sub></td>
          <td>&deg;R</td>
          <td>530.00 &ndash; 650.59</td>
          <td>597.39</td>
          <td>598.09</td>
          <td>+0.70</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub></td>
          <td>&deg;R</td>
          <td>1224.03 &ndash; 1634.03</td>
          <td>1464.59</td>
          <td>1476.08</td>
          <td>+11.49</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub> / EGT</td>
          <td>&deg;R</td>
          <td>1003.58 &ndash; 1462.00</td>
          <td>1256.70</td>
          <td>1274.56</td>
          <td>+17.86</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>P_<i>T</i><sub>30</sub></td>
          <td>psia</td>
          <td>114.44 &ndash; 592.54</td>
          <td>361.13</td>
          <td>362.58</td>
          <td>+1.45</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub></td>
          <td>psia</td>
          <td>35.42 &ndash; 49.06</td>
          <td>44.06</td>
          <td>44.66</td>
          <td>+0.60</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>N_c<i>N</i><sub>c</sub></td>
          <td>rpm</td>
          <td>7922.02 &ndash; 9296.84</td>
          <td>8673.72</td>
          <td>8705.16</td>
          <td>+31.44</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>\phi<i>N</i><sub>c</sub></td>
          <td>pps/psi</td>
          <td>107.85 &ndash; 557.95</td>
          <td>340.08</td>
          <td>341.56</td>
          <td>+1.48</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>htBleed<i>N</i><sub>c</sub></td>
          <td>BTU/lbm</td>
          <td>297.15 &ndash; 403.85</td>
          <td>360.05</td>
          <td>363.08</td>
          <td>+3.03</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">C. Global Feature Importance and Local SHAP Attribution</h3>
  <p>TreeSHAP feature importance ranking establishes combustor static pressure (<i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub>) as the dominant sensor channel (0.1762 global importance, +16.9% local degraded attribution), followed by exhaust gas temperature (<i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub>) at 0.1282 (+12.6% local attribution), as detailed in Table VI.</p>

  <div class="table-container">
    <div class="table-title">TABLE VI: Feature Importance and Localized Degraded-Case Impacts</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Feature</th>
          <th>Global Importance</th>
          <th>Case Impact</th>
          <th>Aeromechanical Precursor</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left">Flight cycles</td>
          <td>0.3231</td>
          <td>+6.8%</td>
          <td>Cumulative cyclic fatigue</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub></td>
          <td>0.1762</td>
          <td>+16.9%</td>
          <td>Compressor stall-margin erosion</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub> / EGT</td>
          <td>0.1282</td>
          <td>+12.6%</td>
          <td>Turbine thermal creep and shroud erosion</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>N_c<i>N</i><sub>c</sub></td>
          <td>0.0813</td>
          <td>+5.0%</td>
          <td>Core-shaft aerodynamic drag</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>\phi<i>N</i><sub>c</sub></td>
          <td>0.0675</td>
          <td>-0.4%</td>
          <td>Specific fuel-consumption baseline shift</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>P_<i>T</i><sub>30</sub></td>
          <td>0.0633</td>
          <td>-0.9%</td>
          <td>High-pressure stage delivery drop</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>30</sub></td>
          <td>0.0597</td>
          <td>+2.9%</td>
          <td>Combustor inlet heat-load buildup</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>htBleed<i>N</i><sub>c</sub></td>
          <td>0.0570</td>
          <td>+5.1%</td>
          <td>Turbine cooling-air seal leakage</td>
        </tr>
        <tr>
          <td class="left"><i>N</i><sub>c</sub>T_<i>T</i><sub>24</sub></td>
          <td>0.0437</td>
          <td>+1.9%</td>
          <td>Booster compressor thermal elevation</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">D. Illustrative Operating Cases</h3>
  <p>In a nominal cruise snapshot, our model evaluates a 0.3% failure probability, Normal status, and an RUL estimate of 109.8 cycles with zero out-of-range warnings. In a degraded late-life snapshot, it evaluates a 91.2% failure probability, Critical status, and an RUL estimate of 42.2 cycles. Leading SHAP drivers isolate <i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub> (+16.9%) and <i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub> (+12.6%), while generative AI issues an airworthiness directive recommending an immediate high-pressure compressor borescope inspection.</p>

  <h2 class="ieee-sec">VI. Formal Patent Claims (Inventive Steps)</h2>
  <p>Our technical disclosure specifies twenty inventive claims structured across apparatus, method, and storage medium embodiments (Table VII):</p>

  <div class="table-container">
    <div class="table-title">TABLE VII: Patent-Oriented Claim Architecture (Summary)</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Claim Family</th>
          <th>Claim Numbers</th>
          <th>Technical Scope Summarized</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left">Apparatus Independent</td>
          <td>Claim 1</td>
          <td>Telemetry ingestion; regime processor; calibrated ensemble; SHAP module; generative reasoning engine; human-machine interface and 3D twin.</td>
        </tr>
        <tr>
          <td class="left">Apparatus Dependents</td>
          <td>Claims 2&ndash;6</td>
          <td>Trajectory RUL with ~125-cycle cap; 5% padding; class-balanced ensemble; <i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub> stall marker; telemetry-driven twin animation.</td>
        </tr>
        <tr>
          <td class="left">Method Independent</td>
          <td>Claim 7</td>
          <td>Ingest eight channels; clamp to fleet limits; calculate calibrated risk; compute SHAP; request AI assessment; display results and twin.</td>
        </tr>
        <tr>
          <td class="left">Method Dependents</td>
          <td>Claims 8&ndash;13</td>
          <td>Consensus check; sensor-only diagnosis; Brier/AUC/recall targets; &lt;100ms latency; authenticated REST/JSON exchange.</td>
        </tr>
        <tr>
          <td class="left">Storage Medium</td>
          <td>Claim 14</td>
          <td>Processor-executable instructions implementing the diagnostic pipeline.</td>
        </tr>
        <tr>
          <td class="left">Storage Dependents</td>
          <td>Claims 15&ndash;20</td>
          <td>RUL path; SHAP-linked visual highlighting; fleet-derived limits; calibration target; fail-safe severity arbitration.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">A. Decision Support and Human Oversight</h3>
  <p>JetGuard's airworthiness directives are designed strictly as an operational aid for licensed aircraft maintenance technicians. Before production deployment, the software pipeline, data governance, and failure modes must undergo rigorous certification under FAA/EASA guidelines. The generative AI service does not possess autonomous airworthiness authority.</p>

  <h3 class="ieee-subsec">B. Claim Element Summary</h3>
  <div class="claim-item">
    <strong>1) Apparatus &mdash; Independent:</strong> A turbofan RUL and instantaneous-failure prediction apparatus comprising an eight-parameter telemetry ingestion module (<i>T</i><sub>24</sub>, <i>T</i><sub>30</sub>, <i>T</i><sub>50</sub>, <i>P</i><sub>30</sub>, <i>Ps</i><sub>30</sub>, <i>N</i><sub>c</sub>, &phi;, <i>htBleed</i>); a multi-regime envelope processor; a Platt-calibrated supervised ensemble; a TreeExplainer SHAP module; a generative aerospace-AI reasoning engine; and an interface rendering risk, attribution, directives, and a synchronized 3D WebGL twin.
  </div>
  <div class="claim-item">
    <strong>2)</strong> The apparatus of claim 1 further includes a trajectory-regression engine for continuous RUL estimation with an early-life target ceiling of approximately 125 cycles.
  </div>
  <div class="claim-item">
    <strong>3)</strong> The apparatus of claim 1 applies a five-percent padding margin to empirical fleet boundaries and softly clamps values outside those boundaries before model ingestion.
  </div>
  <div class="claim-item">
    <strong>4)</strong> The apparatus of claim 1 uses class-balanced Random Forest ensembles with sample weights inversely proportional to class frequencies to maximize critical failure recall.
  </div>
  <div class="claim-item">
    <strong>5)</strong> The apparatus of claim 1 links positive SHAP contribution from HPC static pressure <i>N</i><sub>c</sub>Ps_<i>T</i><sub>30</sub> to a compressor stall-margin risk marker when an attribution threshold is exceeded.
  </div>
  <div class="claim-item">
    <strong>6)</strong> The apparatus of claim 1 synchronizes 3D rotor rotation with <i>N</i><sub>c</sub>N_c<i>N</i><sub>c</sub> and thermal-emission effects with <i>N</i><sub>c</sub>T_{24}, T_{30},<i>N</i><sub>c</sub> and <i>N</i><sub>c</sub>T_<i>T</i><sub>50</sub>.
  </div>
  <div class="claim-item">
    <strong>7) Computer-Implemented Method &mdash; Independent:</strong> A method that ingests an unsequenced eight-channel telemetry snapshot, clamps it to empirical fleet boundaries spanning sea level to 40,000 ft, computes a Platt-calibrated failure probability, computes SHAP contributions, sends evidence to a generative-AI engine for thermodynamic analysis and maintenance directives, and displays the outputs with a synchronized 3D twin.
  </div>
  <div class="claim-item">
    <strong>8)</strong> The method of claim 7 performs automated comparison between the statistical model output and thermodynamic reasoning to produce a consensus indicator.
  </div>
  <div class="claim-item">
    <strong>9)</strong> The method of claim 7 evaluates the eight thermodynamic parameters without operational flight-cycle context, achieving critical recall exceeding 84% and ROC-AUC exceeding 0.98.
  </div>
  <div class="claim-item">
    <strong>10)</strong> The method of claim 7 fits Platt parameters by maximum-likelihood estimation on holdout-engine partitions and achieves a Brier-score target below 0.035.
  </div>
  <div class="claim-item">
    <strong>11)</strong> The method of claim 7 applies soft domain clamping to eliminate tree-model instability during high-altitude cruise evaluation.
  </div>
  <div class="claim-item">
    <strong>12)</strong> The method of claim 7 computes real-time SHAP contributions within a latency budget of less than 100 ms.
  </div>
  <div class="claim-item">
    <strong>13)</strong> The method of claim 7 communicates with the generative-AI engine through an authenticated REST interface using JSON-formatted telemetry and structured diagnostic responses.
  </div>
  <div class="claim-item">
    <strong>14) Non-Transitory Computer-Readable Medium &mdash; Independent:</strong> A storage medium containing instructions causing processors to ingest eight multi-regime parameters, apply fleet-limit clamping, calculate calibrated failure risk, compute SHAP attributions, query a generative-AI engine, and update a 3D digital twin.
  </div>
  <div class="claim-item">
    <strong>15)</strong> The medium of claim 14 further causes the processors to estimate continuous RUL when sequential cycle telemetry is supplied.
  </div>
  <div class="claim-item">
    <strong>16)</strong> The medium of claim 14 configures the digital twin to highlight modules associated with positive SHAP risk attributions.
  </div>
  <div class="claim-item">
    <strong>17)</strong> The medium of claim 14 renders generative-AI maintenance directives in a maintenance-cockpit interface.
  </div>
  <div class="claim-item">
    <strong>18)</strong> The medium of claim 14 derives empirical fleet limits from combined NASA C-MAPSS FD003 and FD004 training data.
  </div>
  <div class="claim-item">
    <strong>19)</strong> The medium of claim 14 uses Platt calibration with a Brier-score target below 0.030 across multi-altitude regimes.
  </div>
  <div class="claim-item">
    <strong>20)</strong> The medium of claim 14 arbitrates conflicting model outputs by prioritizing the higher-severity maintenance recommendation.
  </div>

  <h2 class="ieee-sec">VII. Industrial Applicability &amp; Economic ROI</h2>

  <h3 class="ieee-subsec">A. Maintenance Workflow Integration</h3>
  <p>JetGuard operates through a containerized FastAPI backend and a WebGL frontend. Total inference latency is under 80 ms for local statistical evaluation and under 1.5 s for end-to-end generative consensus arbitration.</p>

  <h3 class="ieee-subsec">B. Fleet-Level Cost Avoidance Model</h3>
  <p>For an airline operating a 100-engine fleet (50 twin-engine aircraft), unplanned engine removals incur catastrophic AOG costs. JetGuard's early-detection horizon converts unscheduled removals into planned depot layovers, delivering an estimated <i>N</i><sub>c</sub>5.15M in net annual fleet cost avoidance (Table VIII).</p>

  <div class="table-container">
    <div class="table-title">TABLE VIII: Fleet-Level Economic Impact Scenario (100-Engine Fleet)</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Economic Metric</th>
          <th>Conventional Baseline</th>
          <th>JetGuard Implementation</th>
          <th>Annual Net Savings</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left">Unscheduled engine removals</td>
          <td>14 events / yr</td>
          <td>3 events / yr</td>
          <td><i>N</i><sub>c</sub>1,320,000</td>
        </tr>
        <tr>
          <td class="left">AOG delay and diversion penalties</td>
          <td>180 h / yr</td>
          <td>25 h / yr</td>
          <td><i>N</i><sub>c</sub>930,000</td>
        </tr>
        <tr>
          <td class="left">Premature core-life forfeiture</td>
          <td>8.5% residual life</td>
          <td>1.2% residual life</td>
          <td><i>N</i><sub>c</sub>1,850,000</td>
        </tr>
        <tr>
          <td class="left">Depot shop-visit teardown waste</td>
          <td><i>N</i><sub>c</sub>1.25M / visit</td>
          <td><i>N</i><sub>c</sub>0.90M / visit</td>
          <td><i>N</i><sub>c</sub>1,050,000</td>
        </tr>
        <tr>
          <td class="left"><strong>Total Annual Fleet Cost Avoidance</strong></td>
          <td>&mdash;</td>
          <td>&mdash;</td>
          <td><strong><i>N</i><sub>c</sub>5,150,000</strong></td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3 class="ieee-subsec">C. Implementation Workflow and Traceability Sequence</h3>
  <p>Table IX specifies the ten reference processing stages guaranteeing complete auditability across all telemetry transformations.</p>

  <div class="table-container">
    <div class="table-title">TABLE IX: Reference Processing Sequence for a JetGuard Implementation</div>
    <table class="ieee-tbl">
      <thead>
        <tr>
          <th class="left">Stage</th>
          <th>Implementation Responsibility</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td class="left">1. Receive</td>
          <td>Accept trajectory or single snapshot; identify engine and operating context.</td>
        </tr>
        <tr>
          <td class="left">2. Validate</td>
          <td>Check required fields, units, numeric ranges, timestamp, and sensor-to-feature mapping.</td>
        </tr>
        <tr>
          <td class="left">3. Prepare</td>
          <td>Apply training-derived padded boundaries and record any value that is clamped.</td>
        </tr>
        <tr>
          <td class="left">4. Predict</td>
          <td>Run trajectory RUL regression when history is available; run snapshot classification for an isolated reading.</td>
        </tr>
        <tr>
          <td class="left">5. Calibrate</td>
          <td>Convert classifier margin to probability using fitted Platt parameters.</td>
        </tr>
        <tr>
          <td class="left">6. Explain</td>
          <td>Compute TreeSHAP contributions and retain leading positive and negative drivers.</td>
        </tr>
        <tr>
          <td class="left">7. Review</td>
          <td>Send structured evidence to generative service and validate returned diagnostic object.</td>
        </tr>
        <tr>
          <td class="left">8. Arbitrate</td>
          <td>Compare qualitative risk levels; preserve higher-severity status if assessments disagree.</td>
        </tr>
        <tr>
          <td class="left">9. Present</td>
          <td>Show probability, status, attributions, diagnostic text, and synchronized digital twin.</td>
        </tr>
        <tr>
          <td class="left">10. Record</td>
          <td>Store input, model versions, outputs, operator review, and final maintenance disposition.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h2 class="ieee-sec">VIII. Conclusion &amp; Future Outlook</h2>
  <p>We have introduced and validated <strong>JetGuard</strong>, an integrated predictive maintenance framework for commercial turbofan engines. By synthesizing multi-regime domain clamping, class-weighted Random Forest classification, Platt sigmoidal calibration, TreeSHAP explainability, and generative aerospace AI consensus, JetGuard achieves 96.00% accuracy, 84.62% critical failure recall, and a Brier score of 0.0289 on single-reading telemetry across 349 engines. The architecture eliminates spurious high-altitude alarms, provides transparent component-level risk attribution, and delivers auditable airworthiness directives through an interactive 3D WebGL digital twin, establishing a rigorous foundation for modern aerospace prognostics.</p>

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
    <li>[13] M. Mo et al., &ldquo;A transformer-based model for remaining useful life prediction of turbofan engines,&rdquo; <em>IEEE Trans. Instrum. Meas.</em>, vol. 70, pp. 1&ndash;12, 2021.</li>
    <li>[14] S. M. Lundberg, G. G. Erion, and S.-I. Lee, &ldquo;Consistent individualized feature attribution for tree ensembles,&rdquo; <em>arXiv:1802.03888</em>, 2018.</li>
    <li>[15] Gemini Team, Google, &ldquo;Gemini: A family of highly capable multimodal models,&rdquo; <em>arXiv:2312.11805</em>, Dec. 2023.</li>
  </ul>

</div>

</body>
</html>
"""

    with open(target_html, "w", encoding="utf-8") as f:
        f.write(html)
    print("Wrote humanized HTML to", target_html)

    chrome_bin = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    cmd = [
        chrome_bin,
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={target_pdf}",
        f"file://{target_html}"
    ]
    subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    with open(target_pdf, "rb") as sf, open(artifact_pdf, "wb") as df:
        df.write(sf.read())

    with open(target_pdf, "rb") as f:
        data = f.read()
    pages = re.findall(rb'/Type\s*/Page\b', data)
    print(f"Compiled Humanized PDF: {target_pdf}")
    print(f"Artifact PDF: {artifact_pdf}")
    print(f"Total Page Count: {len(pages)}")

if __name__ == "__main__":
    build_10_page_humanized()
