import streamlit as st
import pandas as pd
import numpy as np
import joblib as jb
import plotly.graph_objects as go
import os
from datetime import datetime

# -----------------------------------------------------------------------------
# 1. PAGE CONFIG & VIBRANT MODERN MEDICAL THEME
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="HeartGuard AI — Smart Cardiac Health Check",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(135deg, #EEF2FF 0%, #F0FDFA 50%, #FFF1F2 100%);
    color: #1E293B;
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Hide "Press Enter to submit" / input instructions */
div[data-testid="InputInstructions"] {
    display: none !important;
}

header[data-testid="stHeader"] {background: transparent;}
footer {visibility: hidden;}
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 1380px;
}

/* Vibrant Gradient Hero Banner */
.hero-banner {
    background: linear-gradient(120deg, #1E3A8A 0%, #0F766E 55%, #0284C7 100%);
    border-radius: 16px;
    padding: 22px 28px;
    margin-bottom: 20px;
    color: #FFFFFF;
    box-shadow: 0 10px 25px -5px rgba(15, 118, 110, 0.25);
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.hero-title {
    font-size: 1.65rem;
    font-weight: 800;
    letter-spacing: -0.5px;
    margin: 0;
}
.hero-subtitle {
    font-size: 0.95rem;
    color: #CCFBF1;
    margin-top: 4px;
}
.hero-pill {
    background: rgba(255, 255, 255, 0.18);
    backdrop-filter: blur(8px);
    border: 1px solid rgba(255, 255, 255, 0.35);
    padding: 8px 16px;
    border-radius: 30px;
    font-size: 0.82rem;
    font-weight: 700;
    color: #FFFFFF;
}

/* Colorful Section Cards */
.card-indigo {
    background: #FFFFFF;
    border-top: 5px solid #4F46E5;
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 16px;
    box-shadow: 0 4px 15px rgba(79, 70, 229, 0.08);
}
.card-teal {
    background: #FFFFFF;
    border-top: 5px solid #0D9488;
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 16px;
    box-shadow: 0 4px 15px rgba(13, 148, 136, 0.08);
}
.card-amber {
    background: #FFFFFF;
    border-top: 5px solid #F59E0B;
    border-radius: 14px;
    padding: 18px 20px;
    margin-bottom: 16px;
    box-shadow: 0 4px 15px rgba(245, 158, 11, 0.08);
}
.card-result {
    background: #FFFFFF;
    border-radius: 16px;
    padding: 20px 22px;
    margin-bottom: 16px;
    box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    border: 1px solid #E2E8F0;
}

/* Section Topic Titles */
.topic-title-indigo {
    font-size: 1.05rem;
    font-weight: 800;
    color: #3730A3;
    margin-bottom: 12px;
    border-bottom: 2px solid #EEF2FF;
    padding-bottom: 6px;
}
.topic-title-teal {
    font-size: 1.05rem;
    font-weight: 800;
    color: #0F766E;
    margin-bottom: 12px;
    border-bottom: 2px solid #CCFBF1;
    padding-bottom: 6px;
}
.topic-title-amber {
    font-size: 1.05rem;
    font-weight: 800;
    color: #B45309;
    margin-bottom: 12px;
    border-bottom: 2px solid #FEF3C7;
    padding-bottom: 6px;
}

/* Feature Label Styling Above Each Box */
.feature-label {
    font-size: 0.88rem;
    font-weight: 700;
    color: #1E293B;
    margin-bottom: 4px;
    margin-top: 6px;
}
.feature-hint {
    font-size: 0.75rem;
    font-weight: 500;
    color: #64748B;
}

/* Force White Styling on Input Boxes & Dropdowns */
div[data-baseweb="input"] > div,
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 8px !important;
}
div[data-baseweb="input"] input,
div[data-baseweb="select"] span {
    color: #0F172A !important;
}

/* White Secondary Buttons (Patient Sample Presets) */
div.stButton > button[kind="secondary"] {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06) !important;
    transition: all 0.2s ease !important;
}
div.stButton > button[kind="secondary"]:hover {
    background-color: #F8FAFC !important;
    border-color: #4F46E5 !important;
    color: #4F46E5 !important;
}
div.stButton > button[kind="secondary"] p {
    color: inherit !important;
}

/* Primary Action Button ("Check Heart Health Now") */
div.stButton > button[kind="primary"] {
    width: 100%;
    background: linear-gradient(90deg, #4F46E5 0%, #0D9488 100%) !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.75rem 1.2rem !important;
    box-shadow: 0 6px 18px rgba(79, 70, 229, 0.3) !important;
    transition: all 0.2s ease !important;
}
div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(90deg, #4338CA 0%, #0F766E 100%) !important;
    box-shadow: 0 8px 22px rgba(13, 148, 136, 0.4) !important;
    transform: translateY(-1px);
}

/* White Download Button with Dark Text */
div[data-testid="stDownloadButton"] > button {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06) !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stDownloadButton"] > button:hover {
    background-color: #F8FAFC !important;
    border-color: #4F46E5 !important;
    color: #4F46E5 !important;
}
div[data-testid="stDownloadButton"] > button p {
    color: inherit !important;
}

/* White Expander ("View Model Input Numbers") */
div[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1.5px solid #CBD5E1 !important;
    border-radius: 10px !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.06) !important;
}
div[data-testid="stExpander"] details {
    background-color: #FFFFFF !important;
    border-radius: 10px !important;
}
div[data-testid="stExpander"] summary {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}
div[data-testid="stExpander"] summary:hover {
    background-color: #F8FAFC !important;
    color: #4F46E5 !important;
}
div[data-testid="stExpander"] summary p,
div[data-testid="stExpander"] summary svg {
    color: #0F172A !important;
    fill: #0F172A !important;
}

/* Mini KPI Pill Cards */
.kpi-box {
    border-radius: 12px;
    padding: 12px 14px;
    text-align: center;
    border: 1px solid #E2E8F0;
}
.kpi-label {
    font-size: 0.75rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
.kpi-num {
    font-size: 1.35rem;
    font-weight: 800;
    margin-top: 2px;
}
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. LOAD TRAINED MODEL
# -----------------------------------------------------------------------------
MODEL_PATH = r"C:\Users\ELCOT\Exercise\Heart_disease_prediction.joblib"

@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        return None
    return jb.load(MODEL_PATH)

model = load_model()

if model is None:
    st.error(f"⚠️ Model file not found at `{MODEL_PATH}`. Please make sure the file exists.")
    st.stop()

# -----------------------------------------------------------------------------
# 3. QUICK SAMPLE PRESETS
# -----------------------------------------------------------------------------
if "preset" not in st.session_state:
    st.session_state.preset = {
        "Age": 45, "Sex": 0, "ChestPain": 1, "RestingBP": 125,
        "Cholesterol": 210, "FastingBS": 0, "RestingECG": 0,
        "MaxHR": 155, "ExerciseAngina": 0, "Oldpeak": 0.5, "ST_Slope": 0
    }

# -----------------------------------------------------------------------------
# 4. TOP HERO BANNER
# -----------------------------------------------------------------------------
st.markdown("""
<div class="hero-banner">
    <div>
        <div class="hero-title">❤️ HeartGuard AI — Smart Cardiac Health Check</div>
        <div class="hero-subtitle">Easy-to-use medical screening assistant powered by Machine Learning</div>
    </div>
    <div class="hero-pill">✨ AI Accuracy: 85.2% • Instant Report</div>
</div>
""", unsafe_allow_html=True)

# Quick Preset Buttons Bar (White Buttons)
p_col1, p_col2, p_col3 = st.columns([1.4, 1, 1])
with p_col1:
    st.markdown("**Need a quick test?** Click a sample patient profile to auto-fill values:")
with p_col2:
    if st.button("🟢 Load Healthy Patient Sample", type="secondary", use_container_width=True):
        st.session_state.preset = {
            "Age": 38, "Sex": 1, "ChestPain": 1, "RestingBP": 118,
            "Cholesterol": 185, "FastingBS": 0, "RestingECG": 0,
            "MaxHR": 172, "ExerciseAngina": 0, "Oldpeak": 0.0, "ST_Slope": 0
        }
with p_col3:
    if st.button("🔴 Load High-Risk Patient Sample", type="secondary", use_container_width=True):
        st.session_state.preset = {
            "Age": 62, "Sex": 0, "ChestPain": 0, "RestingBP": 155,
            "Cholesterol": 285, "FastingBS": 1, "RestingECG": 2,
            "MaxHR": 108, "ExerciseAngina": 1, "Oldpeak": 2.6, "ST_Slope": 1
        }

st.markdown("<br>", unsafe_allow_html=True)
ps = st.session_state.preset

# -----------------------------------------------------------------------------
# 5. MAIN 2-COLUMN USER-FRIENDLY DASHBOARD
# -----------------------------------------------------------------------------
col_left, col_right = st.columns([1.15, 1.15], gap="large")

# =============================================================================
# LEFT COLUMN: TOPIC & FEATURE DENOTED INPUTS
# =============================================================================
with col_left:
    # TOPIC 1: PATIENT DEMOGRAPHICS & SYMPTOMS
    st.markdown('<div class="card-indigo"><div class="topic-title-indigo">👤 Topic 1: Patient Demographics & Chest Pain</div>', unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="feature-label">1. Age <span class="feature-hint">(in Years)</span></div>', unsafe_allow_html=True)
        Age = st.number_input("Age", min_value=18, max_value=110, value=ps["Age"], label_visibility="collapsed")
    with c2:
        st.markdown('<div class="feature-label">2. Sex <span class="feature-hint">(Male / Female)</span></div>', unsafe_allow_html=True)
        sex_options = ["Male", "Female"]
        sex_choice = st.selectbox("Sex", sex_options, index=ps["Sex"], label_visibility="collapsed")
        Sex = 1 if sex_choice == "Male" else 0

    st.markdown('<div class="feature-label">3. Chest Pain Type <span class="feature-hint">(Symptom Category)</span></div>', unsafe_allow_html=True)
    cp_options = [
        "ASY — No Chest Pain (Asymptomatic)",
        "ATA — Mild / Atypical Chest Pain",
        "NAP — Non-Heart Related Chest Pain",
        "TA — Typical Heart Chest Pain"
    ]
    cp_map = {
        "ASY — No Chest Pain (Asymptomatic)": 0,
        "ATA — Mild / Atypical Chest Pain": 1,
        "NAP — Non-Heart Related Chest Pain": 2,
        "TA — Typical Heart Chest Pain": 3
    }
    cp_choice = st.selectbox("ChestPainType", cp_options, index=ps["ChestPain"], label_visibility="collapsed")
    ChestPainType = cp_map[cp_choice]
    st.markdown('</div>', unsafe_allow_html=True)

    # TOPIC 2: VITALS & BLOOD LAB PANEL
    st.markdown('<div class="card-teal"><div class="topic-title-teal">🩸 Topic 2: Blood Pressure & Lab Biomarkers</div>', unsafe_allow_html=True)
    
    v1, v2 = st.columns(2)
    with v1:
        st.markdown('<div class="feature-label">4. Resting BP <span class="feature-hint">(mm Hg • Normal ~120)</span></div>', unsafe_allow_html=True)
        RestingBP = st.number_input("RestingBP", min_value=60, max_value=240, value=ps["RestingBP"], label_visibility="collapsed")
    with v2:
        st.markdown('<div class="feature-label">5. Cholesterol <span class="feature-hint">(mg/dL • Healthy &lt;200)</span></div>', unsafe_allow_html=True)
        Cholesterol = st.number_input("Cholesterol", min_value=0, max_value=650, value=ps["Cholesterol"], label_visibility="collapsed")

    st.markdown('<div class="feature-label">6. Fasting Blood Sugar <span class="feature-hint">(FastingBS &gt; 120 mg/dL)</span></div>', unsafe_allow_html=True)
    fbs_options = ["0 — Normal (≤ 120 mg/dL)", "1 — High (> 120 mg/dL)"]
    fbs_choice = st.selectbox("FastingBS", fbs_options, index=ps["FastingBS"], label_visibility="collapsed")
    FastingBS = 0 if fbs_choice.startswith("0") else 1
    st.markdown('</div>', unsafe_allow_html=True)

    # TOPIC 3: HEART RATE & ECG STRESS TEST
    st.markdown('<div class="card-amber"><div class="topic-title-amber">💓 Topic 3: Heart Rate & ECG Stress Metrics</div>', unsafe_allow_html=True)
    
    e1, e2 = st.columns(2)
    with e1:
        st.markdown('<div class="feature-label">7. Resting ECG <span class="feature-hint">(Electrocardiogram)</span></div>', unsafe_allow_html=True)
        ecg_options = ["Normal — Normal ECG", "LVH — Thickened Heart Wall", "ST — ST-T Wave Abnormality"]
        ecg_map = {"Normal — Normal ECG": 1, "LVH — Thickened Heart Wall": 0, "ST — ST-T Wave Abnormality": 2}
        ecg_choice = st.selectbox("RestingECG", ecg_options, index=ps["RestingECG"], label_visibility="collapsed")
        RestingECG = ecg_map[ecg_choice]

        st.markdown('<div class="feature-label">9. Exercise Angina <span class="feature-hint">(Pain During Exercise)</span></div>', unsafe_allow_html=True)
        angina_options = ["No (N)", "Yes (Y)"]
        angina_choice = st.selectbox("ExerciseAngina", angina_options, index=ps["ExerciseAngina"], label_visibility="collapsed")
        ExerciseAngina = 0 if angina_choice.startswith("No") else 1

    with e2:
        st.markdown('<div class="feature-label">8. Max Heart Rate <span class="feature-hint">(MaxHR in bpm)</span></div>', unsafe_allow_html=True)
        MaxHR = st.number_input("MaxHR", min_value=60, max_value=220, value=ps["MaxHR"], label_visibility="collapsed")

        st.markdown('<div class="feature-label">11. ST Slope <span class="feature-hint">(Peak Exercise ECG Slope)</span></div>', unsafe_allow_html=True)
        slope_options = ["Up — Upsloping (Healthy)", "Flat — Horizontal (Borderline)", "Down — Downsloping (Warning)"]
        slope_map = {"Up — Upsloping (Healthy)": 2, "Flat — Horizontal (Borderline)": 1, "Down — Downsloping (Warning)": 0}
        slope_choice = st.selectbox("ST_Slope", slope_options, index=ps["ST_Slope"], label_visibility="collapsed")
        ST_Slope = slope_map[slope_choice]

    st.markdown('<div class="feature-label">10. Oldpeak <span class="feature-hint">(ST Depression Score • 0.0 is Normal)</span></div>', unsafe_allow_html=True)
    Oldpeak = st.slider(
        "Oldpeak",
        min_value=-2.6, max_value=6.2, value=float(ps["Oldpeak"]), step=0.1,
        label_visibility="collapsed"
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # SUBMIT BUTTON BELOW ALL DENOTED TOPICS & FEATURES
    st.markdown('<div class="feature-label" style="text-align:center; color:#4338CA;">✅ All 11 Features Ready — Click Below to Analyze</div>', unsafe_allow_html=True)
    submitted = st.button("🔍 Check Heart Health Now", type="primary", use_container_width=True)

# -----------------------------------------------------------------------------
# MODEL PREDICTION CALCULATION
# -----------------------------------------------------------------------------
input_df = pd.DataFrame([{
    "Age": int(Age),
    "Sex": int(Sex),
    "ChestPainType": int(ChestPainType),
    "RestingBP": int(RestingBP),
    "Cholesterol": int(Cholesterol),
    "FastingBS": int(FastingBS),
    "RestingECG": int(RestingECG),
    "MaxHR": int(MaxHR),
    "ExerciseAngina": int(ExerciseAngina),
    "Oldpeak": float(Oldpeak),
    "ST_Slope": int(ST_Slope)
}])

prediction = int(model.predict(input_df)[0])
probs = model.predict_proba(input_df)[0]
healthy_pct = round(float(probs[0]) * 100, 1)
risk_pct = round(float(probs[1]) * 100, 1)

if submitted:
    st.toast("Heart Health Analysis Updated!", icon="✅")

# =============================================================================
# RIGHT COLUMN: CLEAR, COLORFUL DIAGNOSTIC OUTPUT & VISUALS
# =============================================================================
with col_right:
    st.markdown('<div class="card-result">', unsafe_allow_html=True)
    st.markdown("### 📊 Diagnostic Result & Health Report")

    # 1. CLEAR RESULT BANNER
    if prediction == 0:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%); border: 2px solid #10B981; border-radius: 12px; padding: 18px; margin-bottom: 16px;">
            <div style="color: #065F46; font-size: 1.3rem; font-weight: 800;">
                🎉 Good News! Low Risk of Heart Disease
            </div>
            <div style="color: #047857; font-size: 0.95rem; margin-top: 6px;">
                Our AI model predicts a <b>{healthy_pct}% chance of a healthy heart</b> (Risk Score: <b>{risk_pct}%</b>). Maintain regular exercise and a balanced diet!
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #FFF1F2 0%, #FFE4E6 100%); border: 2px solid #E11D48; border-radius: 12px; padding: 18px; margin-bottom: 16px;">
            <div style="color: #9F1239; font-size: 1.3rem; font-weight: 800;">
                ⚠️ Attention: High Risk of Heart Disease Detected
            </div>
            <div style="color: #BE123C; font-size: 0.95rem; margin-top: 6px;">
                Our AI model estimates a <b>{risk_pct}% probability of heart disease</b>. Please share these results with a doctor or cardiologist for a proper medical checkup.
            </div>
        </div>
        """, unsafe_allow_html=True)

    # 2. WHITE KPI SUMMARY CARDS WITH COLORED BORDERS
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f"""
        <div class="kpi-box" style="background:#FFFFFF; border-top: 4px solid #4F46E5; color:#1E293B;">
            <div class="kpi-label" style="color:#4F46E5;">Blood Pressure</div>
            <div class="kpi-num">{RestingBP}</div>
            <div style="font-size:0.7rem; color:#64748B;">mm Hg</div>
        </div>
        """, unsafe_allow_html=True)
    with k2:
        st.markdown(f"""
        <div class="kpi-box" style="background:#FFFFFF; border-top: 4px solid #0D9488; color:#1E293B;">
            <div class="kpi-label" style="color:#0D9488;">Cholesterol</div>
            <div class="kpi-num">{Cholesterol}</div>
            <div style="font-size:0.7rem; color:#64748B;">mg/dL</div>
        </div>
        """, unsafe_allow_html=True)
    with k3:
        st.markdown(f"""
        <div class="kpi-box" style="background:#FFFFFF; border-top: 4px solid #F59E0B; color:#1E293B;">
            <div class="kpi-label" style="color:#D97706;">Max Heart Rate</div>
            <div class="kpi-num">{MaxHR}</div>
            <div style="font-size:0.7rem; color:#64748B;">BPM</div>
        </div>
        """, unsafe_allow_html=True)
    with k4:
        st.markdown(f"""
        <div class="kpi-box" style="background:#FFFFFF; border-top: 4px solid #E11D48; color:#1E293B;">
            <div class="kpi-label" style="color:#E11D48;">Patient Risk</div>
            <div class="kpi-num">{risk_pct}%</div>
            <div style="font-size:0.7rem; color:#64748B;">AI Probability</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # 3. VISUAL RISK GAUGE & HEALTH COMPARISON BAR CHART
    g1, g2 = st.columns(2)
    with g1:
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=risk_pct,
            title={'text': "Heart Risk Meter", 'font': {'size': 15, 'color': '#1E293B', 'family': 'Plus Jakarta Sans'}},
            number={'suffix': "%", 'font': {'size': 28, 'color': '#E11D48' if prediction == 1 else '#059669'}},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "#E11D48" if prediction == 1 else "#10B981"},
                'steps': [
                    {'range': [0, 40], 'color': '#D1FAE5'},
                    {'range': [40, 70], 'color': '#FEF3C7'},
                    {'range': [70, 100], 'color': '#FFE4E6'}
                ],
            }
        ))
        fig_gauge.update_layout(height=210, margin=dict(l=15, r=15, t=40, b=10), paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_gauge, use_container_width=True, config={'displayModeBar': False})

    with g2:
        categories = ["Blood Pressure", "Cholesterol", "Max Heart Rate"]
        patient_vals = [RestingBP, Cholesterol, MaxHR]
        normal_vals = [120, 200, 160]

        fig_bar = go.Figure(data=[
            go.Bar(name="Your Value", x=categories, y=patient_vals, marker_color="#4F46E5"),
            go.Bar(name="Healthy Target", x=categories, y=normal_vals, marker_color="#14B8A6")
        ])
        fig_bar.update_layout(
            title={'text': "Vitals vs. Healthy Target", 'font': {'size': 14, 'color': '#1E293B'}},
            barmode='group',
            height=210,
            margin=dict(l=10, r=10, t=40, b=10),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            legend=dict(orientation="h", yanchor="bottom", y=-0.35, xanchor="center", x=0.5, font=dict(size=10))
        )
        st.plotly_chart(fig_bar, use_container_width=True, config={'displayModeBar': False})

    # 4. SIMPLE HEALTH INSIGHTS FOR THE USER
    st.markdown("#### 💡 Key Health Takeaways")
    tips = []
    if RestingBP > 130:
        tips.append(f"• **Blood Pressure ({RestingBP} mm Hg):** Slightly higher than the ideal 120 mm Hg.")
    else:
        tips.append(f"• **Blood Pressure ({RestingBP} mm Hg):** Within a healthy range.")

    if Cholesterol > 200:
        tips.append(f"• **Cholesterol ({Cholesterol} mg/dL):** Above the recommended 200 mg/dL limit.")
    else:
        tips.append(f"• **Cholesterol ({Cholesterol} mg/dL):** Within a healthy range.")

    if ExerciseAngina == 1:
        tips.append("• **Exercise Chest Pain:** Reported chest discomfort during physical activity.")
    if ST_Slope != 2:
        tips.append(f"• **ECG Exercise Slope:** Shows a **{slope_choice.split(' ')[0]}** pattern during stress.")

    for t in tips:
        st.markdown(t)

    st.markdown("---")
    # Downloadable Report & Raw Data Expander (Both Styled White)
    report_df = input_df.copy()
    report_df["Result"] = "High Risk" if prediction == 1 else "Low Risk"
    report_df["Risk_Percentage"] = risk_pct
    csv_bytes = report_df.to_csv(index=False).encode("utf-8")

    b1, b2 = st.columns(2)
    with b1:
        st.download_button(
            label="📥 Download Patient Report (CSV)",
            data=csv_bytes,
            file_name=f"HeartGuard_Report_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv",
            use_container_width=True
        )
    with b2:
        with st.expander("🔢 View Model Input Numbers"):
            st.dataframe(input_df, use_container_width=True)

    st.caption("⚕️ *Note: This AI tool is for educational and screening purposes only and is not a substitute for professional medical advice.*")
    st.markdown('</div>', unsafe_allow_html=True)