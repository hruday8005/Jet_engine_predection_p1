#!/usr/bin/env python3
"""
Builds a polished 12-slide 16:9 PowerPoint presentation for JetGuard:
/Users/bellahruday/Desktop/supervise_p22/JetGuard_Presentation.pptx
Uses verified project metrics, dataset counts, and real charts from reports/.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Palette
NAVY = RGBColor(10, 22, 40)        # #0A1628
NAVY_MID = RGBColor(18, 38, 68)    # #122644
SKY = RGBColor(14, 165, 233)       # #0EA5E9
TEAL = RGBColor(20, 184, 166)      # #14B8A6
EMERALD = RGBColor(16, 185, 129)   # #10B981
AMBER = RGBColor(245, 158, 11)     # #F59E0B
ROSE = RGBColor(244, 63, 94)       # #F43F5E
BG_LIGHT = RGBColor(248, 250, 252) # #F8FAFC
WHITE = RGBColor(255, 255, 255)
BORDER = RGBColor(203, 213, 225)   # #CBD5E1
TEXT_DARK = RGBColor(15, 23, 42)   # #0F172A
TEXT_MUTED = RGBColor(71, 85, 105) # #475569
SLATE_LIGHT = RGBColor(226, 232, 240)

FONT_NAME = "Calibri"


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_header(slide, title, subtitle, slide_num, total_slides=12):
    # Top Navy Banner
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.98))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    # Accent Teal Stripe
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.05))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = SKY
    stripe.line.fill.background()

    # Title Text
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.1), Inches(11.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_NAME
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Subtitle Text
    sb = slide.shapes.add_textbox(Inches(0.5), Inches(0.58), Inches(11.5), Inches(0.32))
    stf = sb.text_frame
    stf.margin_left = stf.margin_right = stf.margin_top = stf.margin_bottom = 0
    sp = stf.paragraphs[0]
    sp.text = subtitle
    sp.font.name = FONT_NAME
    sp.font.size = Pt(12.5)
    sp.font.color.rgb = RGBColor(148, 163, 184)

    # Top-right tag
    tag = slide.shapes.add_textbox(Inches(11.5), Inches(0.25), Inches(1.4), Inches(0.35))
    ttf = tag.text_frame
    tp = ttf.paragraphs[0]
    tp.alignment = PP_ALIGN.RIGHT
    tp.text = "JETGUARD"
    tp.font.name = FONT_NAME
    tp.font.size = Pt(11)
    tp.font.bold = True
    tp.font.color.rgb = TEAL

    # Footer
    ft = slide.shapes.add_textbox(Inches(0.5), Inches(7.12), Inches(12.333), Inches(0.3))
    ftf = ft.text_frame
    ftf.margin_left = ftf.margin_right = ftf.margin_top = ftf.margin_bottom = 0
    fp = ftf.paragraphs[0]
    fp.text = f"JetGuard: Turbofan Predictive Maintenance Platform  |  Bella Hruday (Lovely Professional University)  |  Slide {slide_num} of {total_slides}"
    fp.font.name = FONT_NAME
    fp.font.size = Pt(9.5)
    fp.font.color.rgb = TEXT_MUTED


def add_card(slide, left, top, width, height, fill_color=WHITE, border_color=BORDER, accent_top_color=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = fill_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()

    if accent_top_color:
        accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.08))
        accent.fill.solid()
        accent.fill.fore_color.rgb = accent_top_color
        accent.line.fill.background()
    return card


def add_bullets(slide, left, top, width, height, items, font_size=13, title=None, title_color=NAVY, space_after=6):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Pt(4)
    tf.margin_top = tf.margin_bottom = Pt(2)

    first = True
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = FONT_NAME
        p.font.size = Pt(font_size + 2.5)
        p.font.bold = True
        p.font.color.rgb = title_color
        p.space_after = Pt(8)
        first = False

    for item in items:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            lead, body = item
            r1 = p.add_run()
            r1.text = f"• {lead}: "
            r1.font.name = FONT_NAME
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = TEXT_DARK

            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT_NAME
            r2.font.size = Pt(font_size)
            r2.font.color.rgb = TEXT_MUTED
        else:
            p.text = f"• {item}"
            p.font.name = FONT_NAME
            p.font.size = Pt(font_size)
            p.font.color.rgb = TEXT_DARK
    return tb


def style_table(table, col_widths, header_bg=NAVY, font_size=10.5):
    for i, w in enumerate(col_widths):
        table.columns[i].width = Inches(w)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            fill = cell.fill
            fill.solid()
            if r_idx == 0:
                fill.fore_color.rgb = header_bg
            elif r_idx % 2 == 1:
                fill.fore_color.rgb = WHITE
            else:
                fill.fore_color.rgb = RGBColor(241, 245, 249)

            for p in cell.text_frame.paragraphs:
                p.font.name = FONT_NAME
                p.font.size = Pt(font_size)
                if r_idx == 0:
                    p.font.bold = True
                    p.font.color.rgb = WHITE
                else:
                    p.font.color.rgb = TEXT_DARK


def add_image_fit(slide, img_path, left, top, max_w, max_h):
    from PIL import Image
    im = Image.open(img_path)
    iw, ih = im.size
    scale = min(max_w / iw, max_h / ih)
    w = iw * scale
    h = ih * scale
    x = left + (max_w - w) / 2.0
    y = top + (max_h - h) / 2.0
    slide.shapes.add_picture(img_path, Inches(x), Inches(y), width=Inches(w), height=Inches(h))


def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # ==========================================================
    # SLIDE 1: TITLE SLIDE
    # ==========================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, NAVY)

    # Decorative accent bar on left
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.22), Inches(7.5))
    bar.fill.solid()
    bar.fill.fore_color.rgb = SKY
    bar.line.fill.background()

    # Pill tag
    pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(0.9), Inches(4.5), Inches(0.42))
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = NAVY_MID
    pill.line.color.rgb = TEAL
    pill.line.width = Pt(1.2)
    ptf = pill.text_frame
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = "AEROSPACE PROGNOSTICS & HEALTH MANAGEMENT"
    pp.font.name = FONT_NAME
    pp.font.size = Pt(11)
    pp.font.bold = True
    pp.font.color.rgb = TEAL

    # Main Title
    tb = s1.shapes.add_textbox(Inches(0.9), Inches(1.55), Inches(11.5), Inches(1.9))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "JetGuard: AI-Powered Turbofan\nEngine Predictive Maintenance"
    p.font.name = FONT_NAME
    p.font.size = Pt(42)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Subtitle
    sb = s1.shapes.add_textbox(Inches(0.9), Inches(3.55), Inches(11.2), Inches(0.9))
    stf = sb.text_frame
    stf.word_wrap = True
    sp = stf.paragraphs[0]
    sp.text = "Multi-Regime Remaining Useful Life (RUL 1 & RUL 2), Calibrated Failure Probability, SHAP Explainability, Google Gemini Second Opinion & 3D WebGL Digital Twin"
    sp.font.name = FONT_NAME
    sp.font.size = Pt(17)
    sp.font.color.rgb = RGBColor(186, 230, 253)

    # 4 KPI Highlight Boxes
    kpis = [
        ("349 Engines", "85,969 Multi-Regime Cycles", SKY),
        ("96.00% Acc", "0.9878 AUC | 0.0289 Brier", TEAL),
        ("12.98 / 13.59", "RUL 2 Test RMSE (Full/Quick)", EMERALD),
        ("3D WebGL Twin", "Real-Time SHAP + Gemini AI", AMBER),
    ]
    for i, (big, sub, col) in enumerate(kpis):
        x = 0.9 + i * 2.95
        card = add_card(s1, x, 4.75, 2.72, 1.25, fill_color=NAVY_MID, border_color=col, accent_top_color=col)
        cbox = s1.shapes.add_textbox(Inches(x + 0.14), Inches(4.92), Inches(2.44), Inches(0.98))
        ctf = cbox.text_frame
        ctf.word_wrap = True
        cp1 = ctf.paragraphs[0]
        cp1.text = big
        cp1.font.name = FONT_NAME
        cp1.font.size = Pt(22)
        cp1.font.bold = True
        cp1.font.color.rgb = WHITE
        cp2 = ctf.add_paragraph()
        cp2.text = sub
        cp2.font.name = FONT_NAME
        cp2.font.size = Pt(11)
        cp2.font.color.rgb = RGBColor(148, 163, 184)

    # Presenter Footer
    ab = s1.shapes.add_textbox(Inches(0.9), Inches(6.4), Inches(11.5), Inches(0.65))
    atf = ab.text_frame
    ap = atf.paragraphs[0]
    ap.text = "Bella Hruday  |  Department of Computer Science & Engineering, Lovely Professional University"
    ap.font.name = FONT_NAME
    ap.font.size = Pt(14)
    ap.font.bold = True
    ap.font.color.rgb = WHITE
    ap2 = atf.add_paragraph()
    ap2.text = "Stack: FastAPI · Scikit-Learn · SHAP · React · Three.js · Google Gemini API · NASA C-MAPSS FD003 & FD004"
    ap2.font.name = FONT_NAME
    ap2.font.size = Pt(11.5)
    ap2.font.color.rgb = RGBColor(148, 163, 184)

    # ==========================================================
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # ==========================================================
    s2 = prs.slides.add_slide(blank)
    set_bg(s2, BG_LIGHT)
    add_header(s2, "Problem Statement & Industry Gaps", "Why conventional turbofan diagnostics struggle during real flight-line maintenance", 2)

    problems = [
        ("1. High Cost of Reactive & Hard-Time Maintenance", ROSE, [
            ("Unplanned AOG Disruptions", "In-flight shutdowns and unscheduled engine removals cause severe flight cancellations and overhaul bottlenecks."),
            ("Wasted Component Life", "Fixed-cycle hard-time schedules replace healthy turbine/compressor modules before their useful life is spent."),
            ("Need", "Shift from schedule-based maintenance to condition-based Remaining Useful Life (RUL) & failure risk forecasting."),
        ]),
        ("2. Missing Flight History at Line Turnaround", AMBER, [
            ("Sequence Model Fragility", "Existing CNN/LSTM/rolling-window models require 20–100 historical cycles to compute rolling averages."),
            ("Single-Snapshot Reality", "During short gate turnarounds or test-cell runs, engineers often have only ONE instantaneous telemetry snapshot."),
            ("Solution Required", "Dedicated single-reading RUL and Failure predictors that work with zero rolling history."),
        ]),
        ("3. Domain Shifts & Uncalibrated Black Boxes", SKY, [
            ("Multi-Regime False Alarms", "Compressor pressure & temperature shift dramatically between sea level and 40,000 ft cruise."),
            ("Uncalibrated Probabilities", "Raw ML confidence scores often fail to reflect true empirical failure odds."),
            ("No Physical Traceability", "Technicians need SHAP component attributions and plain-language directives — not bare scores."),
        ]),
    ]
    for i, (ptitle, pcol, pitems) in enumerate(problems):
        x = 0.5 + i * 4.18
        add_card(s2, x, 1.35, 3.98, 4.75, fill_color=WHITE, border_color=BORDER, accent_top_color=pcol)
        add_bullets(s2, x + 0.16, 1.55, 3.66, 4.4, pitems, font_size=12.5, title=ptitle, title_color=NAVY, space_after=10)

    # Bottom takeaway bar
    add_card(s2, 0.5, 6.28, 12.33, 0.68, fill_color=NAVY_MID, border_color=SKY)
    tb2 = s2.shapes.add_textbox(Inches(0.7), Inches(6.38), Inches(11.9), Inches(0.48))
    p2 = tb2.text_frame.paragraphs[0]
    p2.text = "Core Goal: Deliver an interactive, zero-login diagnostic cockpit providing accurate RUL, calibrated 0–100% failure risk, SHAP insights, and 3D visualization."
    p2.font.name = FONT_NAME
    p2.font.size = Pt(13.5)
    p2.font.bold = True
    p2.font.color.rgb = WHITE

    # ==========================================================
    # SLIDE 3: SOLUTION OVERVIEW & THREE PREDICTIVE ENGINES
    # ==========================================================
    s3 = prs.slides.add_slide(blank)
    set_bg(s3, BG_LIGHT)
    add_header(s3, "JetGuard Solution: Three Integrated Diagnostic Engines", "Supporting both depot fleet history analysis and instant manual single-reading triage", 3)

    engines = [
        ("Engine 1: RUL 1 (Full Sensor History)", SKY, [
            ("Input", "60 rolling/EWMA/baseline features across 17 dynamic channels + batch CSV upload (/predict-file)."),
            ("Best Algorithm", "HistGradientBoostingRegressor (piecewise linear RUL cap = 110 cycles)."),
            ("Test Performance", "RMSE: 11.571 cyc | MAE: 7.109 | R²: 0.8935 | NASA Score: 9,909.9."),
            ("Use Case", "Depot planning & multi-engine fleet CSV health triage."),
        ]),
        ("Engine 2: RUL 2 (Manual Key Parameters)", TEAL, [
            ("Input", "Single-reading manual entry — NO rolling history. Quick (5 values) & Full (13 available values)."),
            ("Best Algorithm", "MLP Neural Net (best validation) + q=0.10/0.90 quantile interval bands (cap = 125)."),
            ("Test Performance", "Full RMSE: 12.975 cyc (R² 0.9009) | Quick RMSE: 13.590 cyc (R² 0.8913)."),
            ("Use Case", "Quick gate-turnaround RUL checks with SHAP & Gemini AI advice."),
        ]),
        ("Engine 3: Failure Probability (0–100%)", ROSE, [
            ("Input", "8 active thermodynamic channels (+ optional cycle) across multi-regime flight conditions."),
            ("Best Algorithm", "Class-balanced Random Forest + Platt sigmoidal calibration (<=30-cycle target)."),
            ("Test Performance", "Accuracy: 96.00% | Critical Recall: 84.62% | ROC-AUC: 0.9878 | Brier: 0.0289."),
            ("Use Case", "Instant percentage risk gauge + 3D engine hotspot highlighting."),
        ]),
    ]
    for i, (etitle, ecol, eitems) in enumerate(engines):
        x = 0.5 + i * 4.18
        add_card(s3, x, 1.32, 3.98, 4.82, fill_color=WHITE, border_color=BORDER, accent_top_color=ecol)
        add_bullets(s3, x + 0.16, 1.52, 3.66, 4.45, eitems, font_size=12.5, title=etitle, title_color=ecol, space_after=9)

    add_card(s3, 0.5, 6.28, 12.33, 0.68, fill_color=RGBColor(236, 253, 245), border_color=EMERALD)
    tb3 = s3.shapes.add_textbox(Inches(0.7), Inches(6.38), Inches(11.9), Inches(0.48))
    p3 = tb3.text_frame.paragraphs[0]
    p3.text = "Dataset Honesty Policy: Missing sensors (Vibration, Oil Temperature, Oil Pressure) are disabled with 'Not available in this dataset' — never fabricated."
    p3.font.name = FONT_NAME
    p3.font.size = Pt(13)
    p3.font.bold = True
    p3.font.color.rgb = RGBColor(6, 95, 70)

    # ==========================================================
    # SLIDE 4: DATASETS & ZERO-LEAKAGE PREPROCESSING
    # ==========================================================
    s4 = prs.slides.add_slide(blank)
    set_bg(s4, BG_LIGHT)
    add_header(s4, "Datasets & Leakage-Free Preprocessing Pipeline", "NASA C-MAPSS turbofan run-to-failure trajectories across single and multi-regime flight envelopes", 4)

    # Table of Datasets
    t_shape = s4.shapes.add_table(6, 6, Inches(0.5), Inches(1.28), Inches(12.33), Inches(2.55))
    tbl = t_shape.table
    headers = ["Dataset File", "Size", "Rows (Cycles)", "Engines", "Cols", "Usage in JetGuard"]
    rows_data = [
        ["data/train_FD003.txt", "4.02 MB", "24,720", "100", "26", "Phase 1 RUL 1 & RUL 2 (70/15/15 engine split)"],
        ["data/test_FD003.txt", "2.70 MB", "16,596", "100", "26", "Unseen test engine CSV evaluation"],
        ["data/train_FD004.txt", "9.87 MB", "61,249", "249", "26", "Combined w/ FD003 for Phase 2 Failure (85,969 cycles)"],
        ["data/test_FD004.txt", "6.64 MB", "41,214", "248", "26", "Multi-regime testing (6 conditions, sea level–40k ft)"],
        ["data/synthetic_engine_data.csv", "4.13 MB", "29,111", "120", "22", "Synthetic fleet fallback reference"],
    ]
    for c, h in enumerate(headers):
        tbl.cell(0, c).text = h
    for r_i, r_vals in enumerate(rows_data, 1):
        for c_i, val in enumerate(r_vals):
            tbl.cell(r_i, c_i).text = val
    style_table(tbl, [2.75, 1.0, 1.45, 1.0, 0.75, 5.38], font_size=11)

    # Left & Right cards below table
    add_card(s4, 0.5, 4.05, 6.0, 2.85, fill_color=WHITE, border_color=BORDER, accent_top_color=SKY)
    add_bullets(s4, 0.68, 4.22, 5.65, 2.55, [
        ("Strict Engine-ID Partitioning", "All cycles of an engine stay in one split (Train / Val / Test), guaranteeing zero cross-engine leakage."),
        ("Train-Only Fitting", "StandardScaler, 5%-padded flight bounds, and healthy/critical medians are computed strictly on training engines."),
        ("Zero-Variance Filtering", "7 constant FD003 channels (e.g., setting_2, setting_3, sensor_1, sensor_5, sensor_16, sensor_18, sensor_19) excluded."),
    ], font_size=12, title="Leakage-Free Splitting & Scaling", title_color=NAVY)

    add_card(s4, 6.83, 4.05, 6.0, 2.85, fill_color=WHITE, border_color=BORDER, accent_top_color=TEAL)
    add_bullets(s4, 7.01, 4.22, 5.65, 2.55, [
        ("Piecewise Linear RUL Caps", "Early-life plateau capped at 110 (RUL 1) or 125 (RUL 2 selected via [110, 120, 125, 130, 140] validation sweep)."),
        ("Multi-Regime Soft Clamping", "FD003+FD004 spans 349 engines across sea level to 40,000 ft with 5% span tolerance padding."),
        ("Ready Test Upload Files", "Created test_upload_fleet_mixed.csv (5 engines) and test_upload_nasa_engines.csv (3 engines)."),
    ], font_size=12, title="Target Engineering & Envelope Control", title_color=NAVY)

    # ==========================================================
    # SLIDE 5: END-TO-END SYSTEM ARCHITECTURE
    # ==========================================================
    s5 = prs.slides.add_slide(blank)
    set_bg(s5, BG_LIGHT)
    add_header(s5, "End-to-End System Architecture", "Modular React + FastAPI + Scikit-Learn + SHAP + Gemini AI + Three.js pipeline", 5)

    stages = [
        ("1. React UI", SKY, "6 Interactive Tabs\nDark / Light Mode\nQuick & Full Forms\nFleet CSV Upload"),
        ("2. FastAPI Guard", TEAL, "Alias Normalization\nMissing Sensor Check\nSoft Range Warnings\n5% Domain Clamping"),
        ("3. ML Inference", EMERALD, "RUL 1 (HistGB)\nRUL 2 (MLP + q10/q90)\nFailure (Platt RF)\nZero Rolling History"),
        ("4. XAI & Gemini", AMBER, "SHAP Attributions\n(Kernel / Tree)\nGemini Second Opinion\n(.env MODE=api/local)"),
        ("5. 3D Digital Twin", ROSE, "Three.js Cutaway\nRotor Spin (Nc)\nThermal Shaders\nHotspot Sync"),
    ]
    for i, (st_title, st_col, st_body) in enumerate(stages):
        x = 0.45 + i * 2.52
        add_card(s5, x, 1.45, 2.25, 2.75, fill_color=WHITE, border_color=st_col, accent_top_color=st_col)
        tb = s5.shapes.add_textbox(Inches(x + 0.12), Inches(1.65), Inches(2.01), Inches(2.4))
        tf = tb.text_frame
        tf.word_wrap = True
        p1 = tf.paragraphs[0]
        p1.alignment = PP_ALIGN.CENTER
        p1.text = st_title
        p1.font.name = FONT_NAME
        p1.font.size = Pt(14.5)
        p1.font.bold = True
        p1.font.color.rgb = st_col
        p1.space_after = Pt(10)

        for line in st_body.split("\n"):
            p = tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            p.text = line
            p.font.name = FONT_NAME
            p.font.size = Pt(11.5)
            p.font.color.rgb = TEXT_DARK
            p.space_after = Pt(4)

        if i < 4:
            arr = s5.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.28), Inches(2.65), Inches(0.21), Inches(0.28))
            arr.fill.solid()
            arr.fill.fore_color.rgb = NAVY
            arr.line.fill.background()

    # API & Artifacts Table
    add_card(s5, 0.45, 4.48, 12.43, 2.45, fill_color=WHITE, border_color=BORDER, accent_top_color=NAVY)
    add_bullets(s5, 0.65, 4.65, 5.9, 2.15, [
        ("GET /rul2/available-parameters", "Serves dataset-driven Quick/Full schemas, training ranges & samples."),
        ("POST /predict-rul2", "Computes point RUL, 80% quantile range, SHAP bars & Gemini advice."),
        ("POST /predict-failure-manual", "Returns calibrated 0–100% risk, TreeSHAP drivers & 3D alerts."),
    ], font_size=11.5, title="Core FastAPI Endpoints (Port 8000)", title_color=NAVY)

    add_bullets(s5, 6.75, 4.65, 5.9, 2.15, [
        ("POST /predict-file & /predict", "Full-history RUL rolling-feature evaluation & CSV fleet triage."),
        ("Saved Artifacts (models/)", "best_model.joblib, rul2_full.pkl, rul2_quick.pkl, failure_single_model.pkl."),
        ("Config Maps (config/)", "rul2_map.json & sensor_map.json generated dynamically from data."),
    ], font_size=11.5, title="Batch Endpoints & Persisted Artifacts", title_color=NAVY)

    # ==========================================================
    # SLIDE 6: RUL 2 KEY PARAMETER MAPPING (QUICK VS FULL)
    # ==========================================================
    s6 = prs.slides.add_slide(blank)
    set_bg(s6, BG_LIGHT)
    add_header(s6, "RUL 2: Dataset-Driven Key Parameter Mapping", "6 of 9 key parameter groups mapped in NASA C-MAPSS FD003; 3 missing sensors honestly disabled", 6)

    t6 = s6.shapes.add_table(10, 5, Inches(0.5), Inches(1.22), Inches(8.15), Inches(5.68)).table
    h6 = ["Target Key Parameter", "Status", "Mapped Column(s)", "FD003 Range", "Mode Usage"]
    d6 = [
        ["1. Engine operating cycles", "AVAILABLE", "cycle", "1 – 525 cyc", "Quick & Full"],
        ["2. Engine temp / EGT", "AVAILABLE", "sensor_4 (T50), T30, T24", "1377 – 1441 °R", "Quick (T50) & Full (all 3)"],
        ["3. Core speed (N2)", "AVAILABLE", "sensor_9 (Nc), NRc", "9018 – 9234 rpm", "Quick (Nc) & Full (both)"],
        ["4. Fan speed (N1)", "AVAILABLE", "sensor_8 (Nf), NRf", "2386.9 – 2388.6 rpm", "Quick (Nf) & Full (both)"],
        ["5. Pressure ratio & press.", "AVAILABLE", "epr, Ps30, P30, P15", "Ps30: 46.7 – 48.4", "Full (4 pressure ch.)"],
        ["6. Fuel flow", "AVAILABLE", "sensor_12 (phi)", "517.8 – 537.4", "Full mode"],
        ["7. Vibration", "SUBSTITUTED*", "Missing -> Ps30 (Quick)", "r = -0.8045 (Ps30)", "Quick Sub / Full Disabled"],
        ["8. Oil temperature", "MISSING", "Not in C-MAPSS", "—", "Disabled in UI"],
        ["9. Oil pressure", "MISSING", "Not in C-MAPSS", "—", "Disabled in UI"],
    ]
    for c, h in enumerate(h6):
        t6.cell(0, c).text = h
    for r_i, r_vals in enumerate(d6, 1):
        for c_i, val in enumerate(r_vals):
            t6.cell(r_i, c_i).text = val
    style_table(t6, [2.05, 1.25, 1.95, 1.45, 1.45], font_size=10)

    # Right explanation cards
    add_card(s6, 8.85, 1.22, 3.98, 2.7, fill_color=WHITE, border_color=SKY, accent_top_color=SKY)
    add_bullets(s6, 9.02, 1.4, 3.65, 2.4, [
        ("Strongest Predictor", "sensor_11 (Ps30) has the highest correlation with RUL in FD003 (r = -0.8045)."),
        ("Physical Rationale", "Static pressure shift captures HPC blade clearance wear & stall-margin loss when accelerometer data is absent."),
    ], font_size=11.5, title="Why Ps30 Substitutes Vibration", title_color=NAVY)

    add_card(s6, 8.85, 4.12, 3.98, 2.78, fill_color=WHITE, border_color=TEAL, accent_top_color=TEAL)
    add_bullets(s6, 9.02, 4.3, 3.65, 2.5, [
        ("Healthy (> 100 cyc)", "Green badge — normal service."),
        ("Watch (50 – 100 cyc)", "Amber badge — plan borescope."),
        ("Critical (< 50 cyc)", "Red badge — immediate shop visit."),
        ("Notes Demo Button", "Tests out-of-range warnings without claiming 320 cyc as real."),
    ], font_size=11.5, title="Health Thresholds & Guardrails", title_color=NAVY)

    # ==========================================================
    # SLIDE 7: RUL 1 & RUL 2 BENCHMARKS + PARITY CHART
    # ==========================================================
    s7 = prs.slides.add_slide(blank)
    set_bg(s7, BG_LIGHT)
    add_header(s7, "RUL 1 & RUL 2 Held-Out Test Benchmarks", "Comparing 60-feature full-history RUL 1 against single-reading RUL 2 (15 untouched test engines)", 7)

    t7 = s7.shapes.add_table(10, 6, Inches(0.5), Inches(1.28), Inches(7.75), Inches(4.1)).table
    h7 = ["Mode & Model", "Feat.", "Test RMSE", "MAE", "R²", "NASA"]
    d7 = [
        ["RUL 1 Full History (HistGB)", "60", "11.571", "7.109", "0.8935", "9,910"],
        ["RUL 2 Full — MLP (Best Val)", "13", "12.975", "8.472", "0.9009", "11,533"],
        ["RUL 2 Full — HistGradientBoost", "13", "12.409", "8.158", "0.9093", "11,262"],
        ["RUL 2 Full — Random Forest", "13", "12.484", "7.854", "0.9082", "11,027"],
        ["RUL 2 Full — Linear Reg.", "13", "18.754", "14.789", "0.7929", "25,492"],
        ["RUL 2 Quick — MLP (Best Val)", "5", "13.590", "8.755", "0.8913", "16,295"],
        ["RUL 2 Quick — HistGradientBoost", "5", "13.326", "8.454", "0.8954", "15,135"],
        ["RUL 2 Quick — Random Forest", "5", "13.348", "8.279", "0.8951", "15,947"],
        ["RUL 2 Quick — Linear Reg.", "5", "19.673", "15.774", "0.7721", "29,618"],
    ]
    for c, h in enumerate(h7):
        t7.cell(0, c).text = h
    for r_i, r_vals in enumerate(d7, 1):
        for c_i, val in enumerate(r_vals):
            t7.cell(r_i, c_i).text = val
    style_table(t7, [2.85, 0.65, 1.1, 0.95, 0.95, 1.25], font_size=10)

    add_card(s7, 0.5, 5.52, 7.75, 1.4, fill_color=WHITE, border_color=TEAL, accent_top_color=TEAL)
    add_bullets(s7, 0.68, 5.66, 7.4, 1.15, [
        ("Minimal Accuracy Loss", "Quick (5 params) adds only +2.02 cycles RMSE vs. 60-feature history; Full adds +1.40 cycles."),
        ("Quantile Intervals", "q=0.10 / q=0.90 bands achieve 89.3% (Full) & 88.8% (Quick) test coverage (~30 cyc avg width)."),
    ], font_size=11.5)

    # Embedded parity chart
    add_card(s7, 8.45, 1.28, 4.38, 5.64, fill_color=WHITE, border_color=BORDER, accent_top_color=NAVY)
    add_image_fit(s7, "reports/predicted_vs_actual.png", 8.58, 1.48, 4.12, 4.9)
    cap7 = s7.shapes.add_textbox(Inches(8.58), Inches(6.42), Inches(4.12), Inches(0.4))
    p7 = cap7.text_frame.paragraphs[0]
    p7.alignment = PP_ALIGN.CENTER
    p7.text = "Predicted vs. Actual RUL Parity (Holdout Test Fleet)"
    p7.font.name = FONT_NAME
    p7.font.size = Pt(10.5)
    p7.font.bold = True
    p7.font.color.rgb = TEXT_MUTED

    # ==========================================================
    # SLIDE 8: PHASE 2 CALIBRATED FAILURE PREDICTION
    # ==========================================================
    s8 = prs.slides.add_slide(blank)
    set_bg(s8, BG_LIGHT)
    add_header(s8, "Phase 2: Calibrated Failure Probability (0–100%)", "Single-reading multi-regime classification across 349 engines (85,969 cycles) with Platt scaling", 8)

    t8 = s8.shapes.add_table(6, 6, Inches(0.5), Inches(1.28), Inches(7.35), Inches(2.55)).table
    h8 = ["Classifier (Holdout 10,488 cyc)", "Acc %", "Recall %", "Prec %", "ROC-AUC", "Brier"]
    d8 = [
        ["Calibrated Random Forest (Prod)", "96.00%", "84.62%", "83.99%", "0.9878", "0.0289"],
        ["HistGradientBoosting", "96.42%", "85.22%", "86.45%", "0.9861", "0.0264"],
        ["Sensor-Only RF (no cycle)", "95.86%", "84.62%", "83.99%", "0.9878", "0.0294"],
        ["MLP (Neural Net)", "95.53%", "76.82%", "86.49%", "0.9806", "0.0345"],
        ["Logistic Regression (Baseline)", "87.01%", "20.26%", "47.45%", "0.8685", "0.0920"],
    ]
    for c, h in enumerate(h8):
        t8.cell(0, c).text = h
    for r_i, r_vals in enumerate(d8, 1):
        for c_i, val in enumerate(r_vals):
            t8.cell(r_i, c_i).text = val
    style_table(t8, [2.75, 0.88, 0.95, 0.88, 1.0, 0.89], font_size=10)

    add_card(s8, 0.5, 4.02, 7.35, 2.9, fill_color=WHITE, border_color=ROSE, accent_top_color=ROSE)
    add_bullets(s8, 0.68, 4.18, 7.0, 2.65, [
        ("8 Active Gas-Path Channels", "T24, T30, T50/EGT, P30, Ps30, Nc, phi, htBleed (+ optional flight cycle)."),
        ("Platt Sigmoidal Calibration", "Minimizes Brier error to 0.0289 so a 70% probability matches ~70% empirical failure odds."),
        ("Operational Risk Bands", "0–30% Normal (Green) | 30–60% Watch (Amber) | 60–100% Critical (Red)."),
        ("Honest Target Notice", "Labels derived from <=30-cycle RUL overhaul margins, explicitly disclosed in the UI."),
    ], font_size=12, title="Calibration, Thresholds & Multi-Regime Bounds", title_color=NAVY)

    # Embedded calibration curve
    add_card(s8, 8.05, 1.28, 4.78, 5.64, fill_color=WHITE, border_color=BORDER, accent_top_color=SKY)
    add_image_fit(s8, "reports/failure_single_calibration_curve.png", 8.18, 1.5, 4.52, 4.85)
    cap8 = s8.shapes.add_textbox(Inches(8.18), Inches(6.42), Inches(4.52), Inches(0.4))
    p8 = cap8.text_frame.paragraphs[0]
    p8.alignment = PP_ALIGN.CENTER
    p8.text = "Platt Probability Calibration Curve (44 Unseen Test Engines)"
    p8.font.name = FONT_NAME
    p8.font.size = Pt(10.5)
    p8.font.bold = True
    p8.font.color.rgb = TEXT_MUTED

    # ==========================================================
    # SLIDE 9: EXPLAINABILITY (SHAP) & ROC/PR DIAGNOSTICS
    # ==========================================================
    s9 = prs.slides.add_slide(blank)
    set_bg(s9, BG_LIGHT)
    add_header(s9, "Explainable AI (SHAP) & Diagnostic Discrimination", "Translating mathematical model outputs into physical gas-path degradation factors", 9)

    add_card(s9, 0.5, 1.28, 7.55, 3.05, fill_color=WHITE, border_color=BORDER, accent_top_color=NAVY)
    add_image_fit(s9, "reports/failure_roc_pr_curve.png", 0.62, 1.42, 7.3, 2.75)

    add_card(s9, 0.5, 4.5, 7.55, 2.42, fill_color=WHITE, border_color=TEAL, accent_top_color=TEAL)
    add_bullets(s9, 0.68, 4.65, 7.2, 2.15, [
        ("RUL 2 SHAP (KernelExplainer)", "Computes per-parameter cycle contributions (~21.5 ms) showing which sensor pulls RUL down or extends life."),
        ("Failure SHAP (TreeExplainer)", "Highlights top 3 likely contributing factors in plain language (e.g., Ps30 stall-margin loss, T50 thermal distress)."),
        ("Your Reading vs. Normal Range", "Mini range bars compare every user input against training min, nominal mean, and max."),
    ], font_size=11.5, title="How SHAP Powers Trustworthy Maintenance Decisions", title_color=NAVY)

    add_card(s9, 8.25, 1.28, 4.58, 5.64, fill_color=WHITE, border_color=BORDER, accent_top_color=AMBER)
    add_image_fit(s9, "reports/failure_feature_importance.png", 8.38, 1.48, 4.32, 4.65)
    cap9 = s9.shapes.add_textbox(Inches(8.38), Inches(6.22), Inches(4.32), Inches(0.55))
    tf9 = cap9.text_frame
    tf9.word_wrap = True
    p9 = tf9.paragraphs[0]
    p9.alignment = PP_ALIGN.CENTER
    p9.text = "Top Predictive Sensors: Ps30 (HPC Static Pressure) & T50 (EGT) dominate degradation detection"
    p9.font.name = FONT_NAME
    p9.font.size = Pt(10.5)
    p9.font.bold = True
    p9.font.color.rgb = TEXT_MUTED

    # ==========================================================
    # SLIDE 10: GEMINI AI SECOND OPINION & 3D DIGITAL TWIN
    # ==========================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, BG_LIGHT)
    add_header(s10, "Generative AI Second Opinion & 3D WebGL Digital Twin", "Combining deterministic ML reliability with Google Gemini reasoning and spatial 3D visualization", 10)

    add_card(s10, 0.5, 1.32, 6.0, 5.58, fill_color=WHITE, border_color=SKY, accent_top_color=SKY)
    add_bullets(s10, 0.7, 1.55, 5.6, 5.15, [
        ("Dual-Mode .env Toggle", "MODE=local runs 100% offline with zero key needed. MODE=api + API_KEY queries Google Gemini as a second opinion."),
        ("Strict Grounded JSON Prompting", "Gemini receives raw sensor readings, local ML output, and top SHAP drivers — never inventing numbers."),
        ("Consensus & Maintenance Directives", "Returns thermodynamic analysis, risk agreement/caution status, and actionable ground-crew steps."),
        ("Graceful Fallback", "If offline or API is unreachable, local ML results & SHAP explanations still render instantaneously."),
    ], font_size=13, title="Google Gemini Aerospace Second Opinion", title_color=NAVY, space_after=12)

    add_card(s10, 6.83, 1.32, 6.0, 5.58, fill_color=WHITE, border_color=TEAL, accent_top_color=TEAL)
    add_bullets(s10, 7.03, 1.55, 5.6, 5.15, [
        ("Realistic PBR 3D Cutaway", "Three.js RoomEnvironment HDR reflections, 22 swept fan blades, 3 LPC + 6 HPC + 6 turbine disks & 14 exhaust chevrons."),
        ("Labeled Sensor Parts in 3D", "6 floating callout badges (Fan N1, LPC T24/P15, HPC T30/P30/Ps30/N2, Combustor phi, HPT htBleed, LPT T50/epr) with Labels On/Off toggle."),
        ("Focused 3D Dashboard", "Clean full-width 3D engine view with direct 'RUL Prediction' and 'Failure Prediction' navigation buttons."),
        ("Full UI Accessibility", "6 tabs (Home, Dashboard 3D, RUL, Failure, Model Results, About) with Dark & Light mode support."),
    ], font_size=12.5, title="3D WebGL Digital Twin & Cockpit UI", title_color=NAVY, space_after=11)

    # ==========================================================
    # SLIDE 11: END-TO-END VERIFICATION & TEST RESULTS
    # ==========================================================
    s11 = prs.slides.add_slide(blank)
    set_bg(s11, BG_LIGHT)
    add_header(s11, "Verified Functional Tests & Batch CSV Results", "All API TestClient checks, monotonicity tests, CSV uploads, and browser UI audits passed", 11)

    t11 = s11.shapes.add_table(7, 4, Inches(0.5), Inches(1.28), Inches(7.55), Inches(3.25)).table
    h11 = ["Test Case", "Mode / Endpoint", "Verified Output", "Status"]
    d11 = [
        ["RUL 2 Healthy Sample", "Quick (5 params)", "112.3 cyc (range [98.3, 125.0]) | Healthy", "PASS"],
        ["RUL 2 Worn Sample", "Quick (5 params)", "25.9 cyc (range [19.6, 52.1]) | Critical", "PASS"],
        ["RUL 2 Healthy / Worn", "Full (13 params)", "112.3 cyc Healthy / 29.8 cyc Critical (3 disabled)", "PASS"],
        ["Validation & Range Guard", "POST /predict-rul2", "HTTP 400 on missing; 5 soft warnings on demo OOR", "PASS"],
        ["Thermodynamic Monotonicity", "Quick Stress Test", "cycle 40/T50 1398 -> 124.4 vs 230/1435 -> 47.2 cyc", "PASS"],
        ["Fleet CSV Triage (5 eng)", "POST /predict-file", "Avg 55.2 cyc (2 Critical, 1 Warning, 2 Normal)", "PASS"],
    ]
    for c, h in enumerate(h11):
        t11.cell(0, c).text = h
    for r_i, r_vals in enumerate(d11, 1):
        for c_i, val in enumerate(r_vals):
            t11.cell(r_i, c_i).text = val
    style_table(t11, [2.05, 1.55, 3.2, 0.75], font_size=10)

    add_card(s11, 0.5, 4.72, 7.55, 2.18, fill_color=WHITE, border_color=EMERALD, accent_top_color=EMERALD)
    add_bullets(s11, 0.68, 4.88, 7.2, 1.9, [
        ("Uploadable Test CSVs Ready", "data/test_upload_fleet_mixed.csv (180 KB, 5 engines) & data/test_upload_nasa_engines.csv (91 KB, 3 engines)."),
        ("Browser QA Passed", "Verified on http://localhost:3000 with zero console or HTTP >= 400 errors in Dark & Light modes."),
    ], font_size=11.5, title="Production Readiness & Browser QA", title_color=NAVY)

    add_card(s11, 8.25, 1.28, 4.58, 5.62, fill_color=WHITE, border_color=BORDER, accent_top_color=NAVY)
    add_image_fit(s11, "reports/failure_confusion_matrix.png", 8.38, 1.48, 4.32, 4.75)
    cap11 = s11.shapes.add_textbox(Inches(8.38), Inches(6.32), Inches(4.32), Inches(0.42))
    p11 = cap11.text_frame.paragraphs[0]
    p11.alignment = PP_ALIGN.CENTER
    p11.text = "Phase 2 Failure Confusion Matrix (Recall-Prioritized)"
    p11.font.name = FONT_NAME
    p11.font.size = Pt(10.5)
    p11.font.bold = True
    p11.font.color.rgb = TEXT_MUTED

    # ==========================================================
    # SLIDE 12: LIMITATIONS, CONCLUSION & FUTURE SCOPE
    # ==========================================================
    s12 = prs.slides.add_slide(blank)
    set_bg(s12, BG_LIGHT)
    add_header(s12, "Limitations, Conclusion & Future Scope", "Honest engineering boundaries and roadmap toward airline operational deployment", 12)

    add_card(s12, 0.5, 1.32, 5.95, 4.35, fill_color=WHITE, border_color=AMBER, accent_top_color=AMBER)
    add_bullets(s12, 0.68, 1.52, 5.6, 4.0, [
        ("Simulated Benchmark Source", "Trained on NASA C-MAPSS thermodynamic simulations rather than real airline flight-line logs."),
        ("Derived Failure Horizon", "Failure labels reflect <=30-cycle overhaul margins rather than recorded catastrophic in-flight failures."),
        ("Missing Sensor Channels", "Vibration, oil temperature & oil pressure are absent in C-MAPSS and intentionally excluded."),
        ("Steady-State Assumption", "Single-reading models expect steady cruise/test-cell points rather than rapid throttle slams."),
    ], font_size=12.5, title="Acknowledged Limitations", title_color=NAVY, space_after=10)

    add_card(s12, 6.88, 1.32, 5.95, 4.35, fill_color=WHITE, border_color=TEAL, accent_top_color=TEAL)
    add_bullets(s12, 7.06, 1.52, 5.6, 4.0, [
        ("Live Airline Telemetry", "Connect FADEC/ACARS streams with real vibration & lubrication oil sensors."),
        ("MES Work-Order Sync", "Integrate directly with Maintenance Execution Systems for automated borescope scheduling."),
        ("On-Premise Edge SLMs", "Deploy quantized local language models for disconnected hangar / airbase operations."),
        ("Shadow Pilot Validation", "Run pre-certification shadow trials alongside licensed powerplant engineers."),
    ], font_size=12.5, title="Future Enhancement Roadmap", title_color=NAVY, space_after=10)

    add_card(s12, 0.5, 5.88, 12.33, 1.02, fill_color=NAVY, border_color=SKY)
    tb12 = s12.shapes.add_textbox(Inches(0.72), Inches(6.02), Inches(11.9), Inches(0.75))
    tf12 = tb12.text_frame
    tf12.word_wrap = True
    p12 = tf12.paragraphs[0]
    p12.alignment = PP_ALIGN.CENTER
    p12.text = "Thank You — Questions & Live Demo at http://localhost:3000"
    p12.font.name = FONT_NAME
    p12.font.size = Pt(20)
    p12.font.bold = True
    p12.font.color.rgb = WHITE
    p12b = tf12.add_paragraph()
    p12b.alignment = PP_ALIGN.CENTER
    p12b.text = "JetGuard: Physics-Informed ML · Platt Calibration · SHAP Attribution · Google Gemini Consensus · 3D Digital Twin"
    p12b.font.name = FONT_NAME
    p12b.font.size = Pt(11.5)
    p12b.font.color.rgb = TEAL

    out_path = "/Users/bellahruday/Desktop/supervise_p22/JetGuard_Presentation.pptx"
    prs.save(out_path)
    print(f"Successfully generated {out_path} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build_presentation()
