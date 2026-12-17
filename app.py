import time
import streamlit as st
import pandas as pd
from hospital_data import load_hospitals

# -----------------------------------------------------------------------------
# 1. PAGE CONFIG & GLOBAL LIGHT-THEME CSS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="ResqPulse: A LifeLine",
    page_icon="🚑",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    /* Soft Ocean Blue to Mint Teal Ombré Background */
    .stApp, [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #BAE6FD 0%, #E0F2FE 45%, #CCFBF1 100%) !important;
        background-attachment: fixed !important;
    }
    [data-testid="stHeader"] {
        background: transparent !important;
    }

    /* Sidebar Background + Darker Ocean Blue Right Outline */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #E0F2FE 0%, #F0FDFA 100%) !important;
        border-right: 2px solid #0284C7 !important;
    }

    /* Typography */
    html, body, p, div, span, label, h1, h2, h3, h4, .stMarkdown, .stDataFrame {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
        color: #0F172A;
    }
    .material-symbols-rounded, .material-icons {
        font-family: 'Material Symbols Rounded', 'Material Icons' !important;
    }
    h1 {
        font-weight: 800 !important;
        letter-spacing: -0.02em !important;
        color: #0F172A !important;
    }
    h2, h3 {
        font-weight: 700 !important;
        letter-spacing: -0.01em !important;
        color: #0F172A !important;
    }

    /* Closed Selectbox Bar + Pure Black Text + Remove Black Arrow Box */
    [data-testid="stSelectbox"] > div > div,
    [data-baseweb="select"],
    [data-baseweb="select"] > div,
    [data-baseweb="select"] > div > div {
        background-color: #E0F2FE !important;
        color: #000000 !important;
        border: 1.5px solid #0284C7 !important;
        border-radius: 8px !important;
    }
    [data-baseweb="select"] > div > div,
    [data-baseweb="select"] div[aria-hidden="true"] {
        border: none !important;
        background-color: transparent !important;
    }
    [data-baseweb="select"] *,
    [data-testid="stSelectbox"] * {
        background-color: transparent !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        fill: #000000 !important;
    }

    /* Open Dropdown Options Menu in Light Sky Blue + Pure Black Text */
    [data-baseweb="popover"],
    [data-baseweb="popover"] > div,
    [data-baseweb="menu"],
    [role="listbox"] {
        background-color: #E0F2FE !important;
        border: 1.5px solid #0284C7 !important;
        border-radius: 8px !important;
    }
    [role="option"],
    [role="option"] * {
        background-color: #E0F2FE !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
    }
    [role="option"]:hover,
    [role="option"]:hover *,
    [aria-selected="true"][role="option"],
    [aria-selected="true"][role="option"] * {
        background-color: #BAE6FD !important;
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        font-weight: 700 !important;
    }

    /* Alert Boxes Styling */
    [data-testid="stAlert"],
    [data-testid="stAlert"] * {
        background: transparent !important;
        background-color: transparent !important;
        color: #0F172A !important;
    }
    [data-testid="stAlert"] {
        background-color: rgba(255, 255, 255, 0.94) !important;
        border-radius: 10px !important;
        box-shadow: 0 3px 10px rgba(15, 23, 42, 0.06) !important;
        padding: 0.7rem 1rem !important;
        margin-bottom: 0.7rem !important;
    }
    [data-testid="stAlert"] p, [data-testid="stAlert"] li, [data-testid="stAlert"] strong {
        font-size: 0.88rem !important;
        line-height: 1.48 !important;
    }

    /* Colourful Alert Tints (Emergency Red, Track 1 Ocean Blue, Track 2 Mint Teal) */
    [data-testid="stAlert"]:has([data-testid="stNotificationContentError"]) {
        background: linear-gradient(135deg, #FEE2E2 0%, #FECACA 100%) !important;
        border-left: 5px solid #DC2626 !important;
    }
    [data-testid="stAlert"]:has([data-testid="stNotificationContentInfo"]) {
        background: linear-gradient(135deg, #E0F2FE 0%, #BAE6FD 100%) !important;
        border-left: 5px solid #0284C7 !important;
    }
    [data-testid="stAlert"]:has([data-testid="stNotificationContentSuccess"]) {
        background: linear-gradient(135deg, #CCFBF1 0%, #99F6E4 100%) !important;
        border-left: 5px solid #0D9488 !important;
    }
    [data-testid="stAlert"]:has([data-testid="stNotificationContentWarning"]) {
        background: linear-gradient(135deg, #FEF3C7 0%, #FDE68A 100%) !important;
        border-left: 5px solid #D97706 !important;
    }

    /* Tactile 3D Pressable Button (works in sidebar & main page) */
.stButton > button,
[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-primary"] {
    background: linear-gradient(135deg, #E0F2FE 0%, #CCFBF1 100%) !important;
    color: #0C4A6E !important;
    border: 1.5px solid #0284C7 !important;
    border-bottom: 4px solid #0369A1 !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.55rem 1.15rem !important;
    box-shadow: 0 4px 10px rgba(2, 132, 199, 0.22) !important;
    transition: transform 0.06s ease, box-shadow 0.06s ease, border-bottom-width 0.06s ease !important;
    cursor: pointer !important;
}

.stButton > button:hover,
[data-testid="stBaseButton-secondary"]:hover,
[data-testid="stBaseButton-primary"]:hover {
    background: linear-gradient(135deg, #BAE6FD 0%, #99F6E4 100%) !important;
    border-color: #0369A1 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 14px rgba(2, 132, 199, 0.28) !important;
}

.stButton > button:active,
[data-testid="stBaseButton-secondary"]:active,
[data-testid="stBaseButton-primary"]:active {
    transform: translateY(3px) !important;
    border-bottom-width: 1.5px !important;
    box-shadow: 0 1px 2px rgba(2, 132, 199, 0.25) !important;
    background: linear-gradient(135deg, #38BDF8 0%, #2DD4BF 100%) !important;
}

.stButton > button:focus,
[data-testid="stBaseButton-secondary"]:focus {
    outline: none !important;
    box-shadow: 0 4px 10px rgba(2, 132, 199, 0.22) !important;
}
    

    /* Inline Code Pills */
    code {
        background-color: #FFFFFF !important;
        color: #0369A1 !important;
        border: 1px solid #7DD3FC !important;
        font-weight: 700 !important;
        padding: 2px 6px !important;
        border-radius: 6px !important;
    }

    /* Custom Cards for Stage 1 & Stage 3 */
    .block-container {
        padding-top: 1.6rem;
        padding-bottom: 2rem;
        max-width: 1360px;
    }
    .glass-card {
        background-color: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(10px);
        border-left: 5px solid #0284C7;
        padding: 1.05rem 1.25rem;
        border-radius: 10px;
        margin-bottom: 0.85rem;
        box-shadow: 0 4px 14px rgba(12, 74, 110, 0.08);
    }
    .glass-card-teal {
        background-color: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(10px);
        border-left: 5px solid #0D9488;
        padding: 1.05rem 1.25rem;
        border-radius: 10px;
        margin-bottom: 0.85rem;
        box-shadow: 0 4px 14px rgba(13, 148, 136, 0.08);
    }
    .glass-card-amber {
        background-color: rgba(255, 255, 255, 0.92);
        backdrop-filter: blur(10px);
        border-left: 5px solid #D97706;
        padding: 1.05rem 1.25rem;
        border-radius: 10px;
        margin-bottom: 0.85rem;
        box-shadow: 0 4px 14px rgba(217, 119, 6, 0.08);
    }
    .card-eyebrow {
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #64748B;
        margin-bottom: 0.2rem;
    }
    .injury-title {
        font-size: 1.32rem;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.35;
        margin: 0.2rem 0 0.55rem 0;
    }
    .badge-mint {
        display: inline-block;
        background-color: #CCFBF1;
        color: #0F766E;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 3px 10px;
        border-radius: 999px;
        border: 1px solid #5EEAD4;
    }
    .badge-blue {
        display: inline-block;
        background-color: #E0F2FE;
        color: #0369A1;
        font-weight: 700;
        font-size: 0.8rem;
        padding: 3px 10px;
        border-radius: 999px;
        border: 1px solid #7DD3FC;
        margin-right: 6px;
        margin-bottom: 6px;
    }

/* =====================================================
   RESQPULSE - PASTEL BOXES WITH MATCHING DARK OUTLINES
   ===================================================== */

/* Emergency Alert - Soft Red */
[data-testid="stAlert"]:has([data-testid="stNotificationContentError"]) {
    background: #FEE2E2 !important;
    border: 1.5px solid #DC2626 !important;
    border-left: 5px solid #DC2626 !important;
    border-radius: 12px !important;
}

/* Information / Hospital - Soft Blue */
[data-testid="stAlert"]:has([data-testid="stNotificationContentInfo"]) {
    background: #E0F2FE !important;
    border: 1.5px solid #0284C7 !important;
    border-left: 5px solid #0284C7 !important;
    border-radius: 12px !important;
}

/* Success / Blood Dispatch - Soft Mint */
[data-testid="stAlert"]:has([data-testid="stNotificationContentSuccess"]) {
    background: #CCFBF1 !important;
    border: 1.5px solid #0D9488 !important;
    border-left: 5px solid #0D9488 !important;
    border-radius: 12px !important;
}

/* Warning / Escalation - Soft Amber */
[data-testid="stAlert"]:has([data-testid="stNotificationContentWarning"]) {
    background: #FEF3C7 !important;
    border: 1.5px solid #D97706 !important;
    border-left: 5px solid #D97706 !important;
    border-radius: 12px !important;
}

/* Stage 1 - Biomechanical Risk Card */
.glass-card {
    background: #E0F2FE !important;
    border: 1.5px solid #0284C7 !important;
    border-left: 5px solid #0284C7 !important;
    border-radius: 12px !important;
}

/* Stage 1 - Trauma Resource Card */
.glass-card-teal {
    background: #CCFBF1 !important;
    border: 1.5px solid #0D9488 !important;
    border-left: 5px solid #0D9488 !important;
    border-radius: 12px !important;
}

/* Stage 3 - Limitation / Warning Card */
.glass-card-amber {
    background: #FEF3C7 !important;
    border: 1.5px solid #D97706 !important;
    border-left: 5px solid #D97706 !important;
    border-radius: 12px !important;
}

/* Smooth hover effect for custom cards */
.glass-card,
.glass-card-teal,
.glass-card-amber {
    transition: all 0.2s ease-in-out;
}

.glass-card:hover,
.glass-card-teal:hover,
.glass-card-amber:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 16px rgba(15, 23, 42, 0.12);
}


.emergency-dispatch-banner {
    background-color: #FEE2E2 !important;
    border: 2px solid #DC2626 !important;
    border-left: 7px solid #B91C1C !important;
    border-radius: 12px !important;
    padding: 16px 20px !important;
    margin: 12px 0 16px 0 !important;
    color: #7F1D1D !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
    box-shadow: 0 3px 10px rgba(220, 38, 38, 0.10) !important;
}

.emergency-dispatch-banner,
.emergency-dispatch-banner p,
.emergency-dispatch-banner span,
.emergency-dispatch-banner strong {
    color: #7F1D1D !important;
    -webkit-text-fill-color: #7F1D1D !important;
    opacity: 1 !important;
}

.emergency-dispatch-banner strong {
    color: #991B1B !important;
    -webkit-text-fill-color: #991B1B !important;
}


/* FORCE DARK, READABLE TEXT IN STAGE 2 & 3 */

.dispatch-patient,
.dispatch-blood,
.er-trauma-card,
.er-handover-card {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
}

/* All text elements */
.dispatch-patient *,
.dispatch-blood *,
.er-trauma-card *,
.er-handover-card * {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    opacity: 1 !important;
}

/* Headings */
.dispatch-patient b,
.dispatch-blood b,
.er-trauma-card b,
.er-handover-card b {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    font-weight: 800 !important;
}

/* Paragraphs */
.dispatch-patient p,
.dispatch-blood p,
.er-trauma-card p,
.er-handover-card p {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    line-height: 1.6 !important;
}

#MainMenu {visibility: hidden;}
header {visibility: hidden;}
footer {visibility: hidden;}

div[data-testid="stToast"] {
    background-color: #991b1b !important;
    color: #ffffff !important;
    border: 1px solid #fecaca !important;
}
div[data-testid="stToast"] * {
    color: #ffffff !important;
}

/* Fix the dropdown arrow SVG (keep outer SVG clear, only colour the arrow path) */
[data-baseweb="select"] svg {
    fill: none !important;
}
[data-baseweb="select"] svg path {
    fill: #0F172A !important;
}


}
/* Clean Light Theme for Hospital Resource Table */
[data-testid="stTable"] table {
    background-color: rgba(255, 255, 255, 0.95) !important;
    color: #0F172A !important;
    border-radius: 10px !important;
    overflow: hidden !important;
    border: 1.5px solid #0284C7 !important;
}
[data-testid="stTable"] th {
    background-color: #BAE6FD !important;
    color: #0C4A6E !important;
    font-weight: 800 !important;
}
[data-testid="stTable"] td {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border-bottom: 1px solid #E0F2FE !important;
}
/* Maximum-Specificity Toggle Switch Track (OFF state) */
html body [data-testid="stSidebar"] [role="switch"],
html body [data-testid="stSidebar"] [aria-checked="false"],
html body [data-testid="stSidebar"] [data-baseweb="checkbox"] > div:first-child,
html body [data-testid="stSidebar"] .stCheckbox label > div:first-child {
    background-color: #64748B !important;
    background: #64748B !important;
    border: 2px solid #334155 !important;
    opacity: 1 !important;
}

/* Maximum-Specificity Toggle Switch Track (ON state) */
html body [data-testid="stSidebar"] [role="switch"][aria-checked="true"],
html body [data-testid="stSidebar"] [aria-checked="true"],
html body [data-testid="stSidebar"] [data-baseweb="checkbox"]:has(input:checked) > div:first-child,
html body [data-testid="stSidebar"] .stCheckbox label:has(input:checked) > div:first-child {
    background-color: #0284C7 !important;
    background: #0284C7 !important;
    border: 2px solid #0369A1 !important;
}

/* Toggle Switch Circular Knob */
html body [data-testid="stSidebar"] [role="switch"] > div,
html body [data-testid="stSidebar"] [aria-checked] > div,
html body [data-testid="stSidebar"] [data-baseweb="checkbox"] > div:first-child > div {
    background-color: #FFFFFF !important;
    background: #FFFFFF !important;
    box-shadow: 0 1px 4px rgba(15, 23, 42, 0.45) !important;
}

/* Numeric Range Sliders (st.slider) Track & Thumb */
[data-baseweb="slider"] > div > div {
    background-color: #94A3B8 !important;   /* Unfilled slider bar */
}
[data-baseweb="slider"] > div > div > div:first-child {
    background-color: #0284C7 !important;   /* Filled active slider bar */
}
[data-baseweb="slider"] div[role="slider"] {
    background-color: #0369A1 !important;   /* Slider handle */
    border: 2px solid #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)
# -----------------------------------------------------------------------------
# 2. SIDEBAR CONTROLS
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 1. Crash & Telemetry Simulator")
    scenario = st.sidebar.radio(
        "Load Crash Scenario Preset",
        [
            "Highway Frontal Collision (Severe Torso/Hemorrhage)",
            "Two-Wheeler Highway Skid (Cranial/Neuro Trauma)",
            "Moderate Side-Swipe (3G–8G Voice Check)",
            "Low-Battery Phone Shutdown (False-Positive Guard)",
            "Custom Sensor Input"
        ]
    )

    if scenario == "Custom Sensor Input":
        st.markdown("### Custom Telemetry Sliders")
        custom_vehicle = st.sidebar.radio("Vehicle Type", ["Four-Wheeler", "Two-Wheeler", "Commercial Truck"])
        custom_impact = st.sidebar.radio("Impact Vector", ["Frontal", "Lateral Side-Swipe", "Rollover", "Rear-End"])
        custom_speed = st.slider("Pre-Crash Speed (km/h)", 10.0, 160.0, 85.0, step=1.0)
        custom_delta_v = st.slider("Velocity Change Δv (km/h)", 2.0, 120.0, 55.0, step=1.0)
        custom_peak_g = st.slider("Peak Deceleration (G-Force)", 1.0, 25.0, 12.5, step=0.1)

    st.markdown("---")
    st.markdown("## 2. Phone Fail-Safe & Edge Conditions")
    dead_mans_switch = st.toggle("Simulate Phone Destroyed on Impact (Dead-Man's Switch)", value=True)
    bystander_corroborated = st.toggle("Corroborated by Passing Traffic / 1-Tap Bystander", value=True)
    low_battery_flag = st.toggle("Phone Sent LOW_BATTERY_SHUTDOWN at 2%", value=False)
    rural_sms_fallback = st.toggle("Simulate Rural 4G Drop (Offline SMS Fallback)", value=False)
    stale_blood_check = st.toggle("Simulate Stale e-RaktKosh Timestamp (>6 hrs)", value=False)

# -----------------------------------------------------------------------------
# 3. SCENARIO TELEMETRY & TRIAGE ENGINE (DETERMINISTIC BIOMECHANICAL RULES)
# -----------------------------------------------------------------------------
SCENARIOS = {
    "Highway Frontal Collision (Severe Torso/Hemorrhage)": {
        "vehicle": "Four-Wheeler",
        "impact": "Frontal",
        "speed": 94.0,
        "delta_v": 64.0,
        "peak_g": 14.8,
        "injury": "High Torso / Internal Hemorrhage Risk",
        "rule_basis": "Rule-Based Kinematics Match (Δv ≥ 45 km/h & Peak ≥ 10G)",
        "triage_level": "CRITICAL (Red — Immediate Surgical & Blood Mobilization)",
        "requires_ot": True,
        "requires_surgeon": True,
        "requires_ct": True,
        "requires_neuro": False,
        "blood_units_needed": 4,
        "blood_type": "O-Negative PRC",
        "patient_eta": 14,
        "blood_eta": 12,
        "hospital_a": "Apollo Trauma & Emergency Centre (Level-1)",
        "hospital_b": "District e-RaktKosh Regional Blood Bank"
    },
    "Two-Wheeler Highway Skid (Cranial/Neuro Trauma)": {
        "vehicle": "Two-Wheeler",
        "impact": "High-Speed Skid + Helmet Impact",
        "speed": 78.0,
        "delta_v": 52.0,
        "peak_g": 16.2,
        "injury": "Severe Traumatic Brain Injury (TBI) & Cranial Trauma",
        "rule_basis": "Unprotected Two-Wheeler High-G Threshold Match (≥ 10G)",
        "triage_level": "CRITICAL (Red — Immediate Neurosurgical & CT Suite)",
        "requires_ot": True,
        "requires_surgeon": True,
        "requires_ct": True,
        "requires_neuro": True,
        "blood_units_needed": 2,
        "blood_type": "O-Negative PRC",
        "patient_eta": 15,
        "blood_eta": 11,
        "hospital_a": "KIMS Super-Specialty Neuro & Trauma Hub",
        "hospital_b": "Red Cross e-RaktKosh Cold-Chain Depot"
    },
    "Moderate Side-Swipe (3G–8G Voice Check)": {
        "vehicle": "Four-Wheeler",
        "impact": "Lateral Side-Swipe",
        "speed": 46.0,
        "delta_v": 22.0,
        "peak_g": 6.1,
        "injury": "Suspected Clavicle / Moderate Blunt Force",
        "rule_basis": "Mid-Tier Kinematics Band (3G–8G Telemetry Rule)",
        "triage_level": "URGENT (Yellow — 108 BLS Ambulance & Tele-Triage)",
        "requires_ot": False,
        "requires_surgeon": False,
        "requires_ct": True,
        "requires_neuro": False,
        "blood_units_needed": 0,
        "blood_type": "None",
        "patient_eta": 18,
        "blood_eta": 0,
        "hospital_a": "City General Emergency & Diagnostics",
        "hospital_b": "N/A"
    },
    "Low-Battery Phone Shutdown (False-Positive Guard)": {
        "vehicle": "Four-Wheeler",
        "impact": "None (Normal Highway Deceleration)",
        "speed": 32.0,
        "delta_v": 4.5,
        "peak_g": 1.4,
        "injury": "No Biomechanical Trauma Detected",
        "rule_basis": "OS Shutdown Flag + Sub-2G Kinematic Filter",
        "triage_level": "SUPPRESSED (Green — Graceful Battery Power-Off Logged)",
        "requires_ot": False,
        "requires_surgeon": False,
        "requires_ct": False,
        "requires_neuro": False,
        "blood_units_needed": 0,
        "blood_type": "None",
        "patient_eta": 0,
        "blood_eta": 0,
        "hospital_a": "No Dispatch Required",
        "hospital_b": "N/A"
    }
}

if scenario == "Custom Sensor Input":
    if custom_peak_g >= 10.0 or custom_delta_v >= 45.0:
        is_neuro = custom_vehicle == "Two-Wheeler" or custom_impact == "Rollover"
        res = {
            "vehicle": custom_vehicle,
            "impact": custom_impact,
            "speed": custom_speed,
            "delta_v": custom_delta_v,
            "peak_g": custom_peak_g,
            "injury": "Severe Cranial / Polytrauma Risk" if is_neuro else "High Torso / Internal Hemorrhage Risk",
            "rule_basis": "Custom Sensor Threshold Match (Δv ≥ 45 km/h or Peak ≥ 10G)",
            "triage_level": "CRITICAL (Red — Immediate Surgical & Blood Mobilization)",
            "requires_ot": True,
            "requires_surgeon": True,
            "requires_ct": True,
            "requires_neuro": is_neuro,
            "blood_units_needed": 4 if custom_peak_g >= 13.0 else 2,
            "blood_type": "O-Negative PRC",
            "patient_eta": 14,
            "blood_eta": 11,
            "hospital_a": "Apollo Trauma & Emergency Centre (Level-1)",
            "hospital_b": "District e-RaktKosh Regional Blood Bank"
        }
    elif custom_peak_g >= 3.0:
        res = {
            "vehicle": custom_vehicle,
            "impact": custom_impact,
            "speed": custom_speed,
            "delta_v": custom_delta_v,
            "peak_g": custom_peak_g,
            "injury": "Moderate Blunt-Force / Orthopedic Trauma",
            "rule_basis": "Custom Sensor Mid-Tier Band (3G–9.9G)",
            "triage_level": "URGENT (Yellow — 108 BLS Ambulance & Tele-Triage)",
            "requires_ot": False,
            "requires_surgeon": False,
            "requires_ct": True,
            "requires_neuro": False,
            "blood_units_needed": 0,
            "blood_type": "None",
            "patient_eta": 18,
            "blood_eta": 0,
            "hospital_a": "City General Emergency & Diagnostics",
            "hospital_b": "N/A"
        }
    else:
        res = {
            "vehicle": custom_vehicle,
            "impact": custom_impact,
            "speed": custom_speed,
            "delta_v": custom_delta_v,
            "peak_g": custom_peak_g,
            "injury": "Sub-Threshold Kinematics (No Severe Trauma)",
            "rule_basis": "Sub-3G Kinematic Filter (Below Dispatch Threshold)",
            "triage_level": "ADVISORY (Green — Automated Voice Wellness Check Only)",
            "requires_ot": False,
            "requires_surgeon": False,
            "requires_ct": False,
            "requires_neuro": False,
            "blood_units_needed": 0,
            "blood_type": "None",
            "patient_eta": 0,
            "blood_eta": 0,
            "hospital_a": "No Dispatch Required",
            "hospital_b": "N/A"
        }
else:
    res = SCENARIOS[scenario]

is_suppressed = (
    low_battery_flag
    or scenario == "Low-Battery Phone Shutdown (False-Positive Guard)"
    or (scenario == "Custom Sensor Input" and custom_peak_g < 3.0)
)

# -----------------------------------------------------------------------------
# 4. HEADER & TOP EMERGENCY STATUS BANNER
# -----------------------------------------------------------------------------
st.title("🚑 ResqPulse: A LifeLine")
st.markdown("Next-Gen 108 Trauma Dispatch | Emergency Care that Saves Crash Victims")
st.markdown("---")

if is_suppressed:
    st.markdown("""
    <div class="dispatch-safe-banner">
        <strong>✅ DISPATCH WITHHELD / FALSE-POSITIVE GUARD ACTIVE</strong>
        <p>Kinematics below severe trauma threshold or device logged
        LOW_BATTERY_SHUTDOWN. Emergency dispatch withheld.</p>
    </div>
    """, unsafe_allow_html=True)

else:
    trigger_sources = []

    if dead_mans_switch:
        trigger_sources.append("3-Layer Cloud Dead-Man's Switch")

    if bystander_corroborated:
        trigger_sources.append("Passing Traffic / 1-Tap Bystander")

    if rural_sms_fallback:
        trigger_sources.append("Offline Compressed SMS Telemetry")

    trigger_text = " + ".join(trigger_sources) if trigger_sources else "On-Device Impact Sensor"

    st.markdown(f"""
    <div class="emergency-dispatch-banner">
        <strong>🚨 EMERGENCY DISPATCH ACTIVE</strong>
        <p>Trigger: {trigger_text}</p>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 5. STAGE 1: BIOMECHANICAL RISK & PREDICTED TRAUMA RESOURCES
# -----------------------------------------------------------------------------
col1, col2 = st.columns([1.25, 1])

with col1:
    st.subheader("🧠 Stage 1: Biomechanical Risk Triage")
    st.markdown(f"""
    <div class="glass-card">
        <div class="card-eyebrow">Probable Injury Zone</div>
        <div class="injury-title">{res['injury']}</div>
        <span class="badge-mint">✓ {res['rule_basis']}</span>
    </div>
    """, unsafe_allow_html=True)

    g_status = "🔴 Severe Threshold Exceeded (≥ 10G)" if res["peak_g"] >= 10.0 else ("🟡 Mid-Band Impact (3G–9.9G)" if res["peak_g"] >= 3.0 else "🟢 Sub-Threshold (< 3G)")
    dv_status = "🔴 High Energy Transfer (≥ 45 km/h)" if res["delta_v"] >= 45.0 else ("🟡 Moderate Change (15–44 km/h)" if res["delta_v"] >= 15.0 else "🟢 Minimal Change (< 15 km/h)")
    veh_status = "⚠️ Unprotected Two-Wheeler (Elevated Cranial Weighting)" if res["vehicle"] == "Two-Wheeler" else "🛡️ Cabin-Protected Vehicle"

    st.markdown(f"""
    <div class="glass-card" style="margin-top: 0.9rem; padding: 1.2rem 1.4rem;">
        <div class="card-eyebrow">Decision Transparency — Why This Risk Category Was Assigned</div>
        <ul style="margin: 0.55rem 0 0 0; padding-left: 1.2rem; line-height: 1.8; color: #0F172A;">
            <li><strong>Peak Deceleration ({res['peak_g']} G):</strong> {g_status}</li>
            <li><strong>Velocity Change Δv ({res['delta_v']} km/h):</strong> {dv_status}</li>
            <li><strong>Vehicle Factor ({res['vehicle']}):</strong> {veh_status}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"**Triage Priority:** {res['triage_level']}")
    st.markdown(
        f"**Kinematics:** {res['vehicle']} | {res['impact']} | "
        f"**Speed:** `{res['speed']} km/h` | **Δv:** `{res['delta_v']} km/h` | **Peak:** `{res['peak_g']} G`"
    )
with col2:
    st.subheader("🩺 Predicted Trauma Resource Needs")
    needs_badges = []
    if res["requires_ot"]:
        needs_badges.append("🏥 Trauma Operating Theatre (OT)")
    if res["requires_surgeon"]:
        needs_badges.append("👨‍⚕️ On-Call Trauma Surgeon")
    if res["requires_neuro"]:
        needs_badges.append("🧠 Neurosurgeon & ICU")
    if res["requires_ct"]:
        needs_badges.append("🩻 Rapid Trauma CT Scan")
    if res["blood_units_needed"] > 0:
        needs_badges.append(f"🩸 {res['blood_units_needed']} Units {res['blood_type']}")

    badges_html = "".join(f'<span class="badge-blue">{b}</span>' for b in needs_badges) or (
        '<span class="badge-mint">✓ No Emergency Trauma Bay Needed</span>'
    )

    channel_status = (
        "📡 <b>Offline 160-Byte SMS Packet</b> (2G/GSM Fallback Active)"
        if rural_sms_fallback
        else "🌐 <b>4G/5G Low-Latency Cloud Telemetry</b> (<180ms Ping)"
    )

    st.markdown(f"""
    <div class="glass-card-teal">
        <div class="card-eyebrow">Auto-Matched Hospital Capability Filter</div>
        <div style="margin: 0.45rem 0 0.7rem 0;">{badges_html}</div>
        <div style="font-size: 0.85rem; color: #334155;">
            <b>Uplink Mode:</b> {channel_status}<br>
            <b>Selected Destination:</b> {res['hospital_a']}
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# -----------------------------------------------------------------------------
# 6. STAGE 2: SPLIT-RESOURCE PARALLEL DISPATCH & 108 AUTO-ESCALATION
# -----------------------------------------------------------------------------
st.subheader("🏥 Stage 2: Split-Resource Parallel Dispatch")
# --- STAGE 2: DUAL-TRACK DISPATCH ---
st.markdown("### 2. Dual-Track Emergency Dispatch & Response Tracking")

ack_108 = '<span style="background:#DCFCE7; color:#166534; border:1px solid #16A34A; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">● ACKNOWLEDGED (4s)</span>'

    # Checks if your hospital SLA timer escalated or is still pending/acknowledged
if st.session_state.get("hospital_acknowledged", False):
        ack_hosp = '<span style="background:#DCFCE7; color:#166534; border:1px solid #16A34A; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">● ER CONFIRMED</span>'
elif st.session_state.get("sla_elapsed", 0) >= 20:
        ack_hosp = '<span style="background:#FEE2E2; color:#991B1B; border:1px solid #DC2626; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">⚡ ESCALATED TO BACKUP</span>'
else:
        ack_hosp = '<span style="background:#FEF3C7; color:#92400E; border:1px solid #D97706; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">⏳ PENDING ER ACK</span>'

ack_blood = (
        '<span style="background:#DCFCE7; color:#166534; border:1px solid #16A34A; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">● COLD-CHAIN DISPATCHED</span>'
        if res["blood_units_needed"] > 0
        else '<span style="background:#F1F5F9; color:#475569; border:1px solid #CBD5E1; padding:4px 11px; border-radius:999px; font-weight:800; font-size:0.8rem;">— NOT REQUIRED</span>'
    )

st.markdown(f"""
    <div style="display:flex; gap:14px; flex-wrap:wrap; margin: 0.75rem 0 1.25rem 0;">
        <div class="glass-card" style="flex:1; min-width:210px; margin-bottom:0;">
            <div class="card-eyebrow">108 Control Room</div>
            <div style="margin-top:8px;">{ack_108}</div>
        </div>
        <div class="glass-card" style="flex:1; min-width:210px; margin-bottom:0;">
            <div class="card-eyebrow">Trauma Hospital ER</div>
            <div style="margin-top:8px;">{ack_hosp}</div>
        </div>
        <div class="glass-card-teal" style="flex:1; min-width:210px; margin-bottom:0;">
            <div class="card-eyebrow">e-RaktKosh Blood Bank</div>
            <div style="margin-top:8px;">{ack_blood}</div>
        </div>
    </div>
""", unsafe_allow_html=True)

hospital_df = load_hospitals()

st.markdown("### 🏥 Hospital Resource Dashboard")
# Format Distance to 1 decimal place (e.g., 12.4 instead of 12.4000)
st.table(hospital_df.style.format("{:.1f}", subset=hospital_df.select_dtypes(include="float").columns))


if not is_suppressed and res["blood_units_needed"] > 0:

    if stale_blood_check:
        st.warning(
            "⚠️ **e-RaktKosh Data Freshness Safeguard:** "
            "Hospital B inventory timestamp is >6 hours old. "
            f"Automated verification ping sent "
            f"(Confirmed: {res['blood_units_needed']} O-Neg units ready)."
        )

    st.markdown("### ⚡ Simultaneous Dual-Track Mobilization")

    c_a, c_b = st.columns(2)

    with c_a:
        st.markdown(f"""
        <div class="dispatch-patient">
            <div class="card-eyebrow">TRACK 1 · PATIENT DISPATCH</div>
            <h3>🚑 Patient → {res['hospital_a']}</h3>
            <p>• 108 ALS Ambulance dispatched</p>
            <p>• Green-corridor route locked to Trauma Bay</p>
            <p><strong>Simulated Victim ETA:</strong>
            {res['patient_eta']} mins</p>
        </div>
        """, unsafe_allow_html=True)

    with c_b:
        st.markdown(f"""
        <div class="dispatch-blood">
            <div class="card-eyebrow">TRACK 2 · BLOOD DISPATCH</div>
            <h3>🩸 Blood → {res['hospital_a']}</h3>
            <p>• e-RaktKosh Cold-Chain Courier from
            {res['hospital_b']}</p>
            <p>• {res['blood_units_needed']} Units {res['blood_type']}</p>
            <p><strong>Simulated Blood ETA:</strong>
            {res['blood_eta']} mins</p>
            <p>Blood arrives {res['patient_eta'] - res['blood_eta']}
            mins before patient (simulated).</p>
        </div>
        """, unsafe_allow_html=True)

elif not is_suppressed:
    st.info(
        "🚑 **Standard Single-Track Dispatch:** "
        "108 BLS Ambulance dispatched; surgical blood relay not required."
    )


    st.markdown("### ⚡ Simultaneous Dual-Track Mobilization")
    c_a, c_b = st.columns(2)
    with c_a:
        st.info(
            f"**🚑 Track 1: Patient → {res['hospital_a']}**\n\n"
            f"• 108 ALS Ambulance dispatched (Bypassing local clinic lacking OT/CT)\n"
            f"• Green-corridor route locked to Trauma Bay\n"
            f"• **Simulated Victim ETA:** `{res['patient_eta']} mins`"
        )
    with c_b:
        st.success(
            f"**🩸 Track 2: Blood → {res['hospital_a']}**\n\n"
            f"• e-RaktKosh Cold-Chain Courier from {res['hospital_b']}\n"
            f"• {res['blood_units_needed']} Units {res['blood_type']} in temperature-monitored box\n"
            f"• **Simulated Blood ETA:** `{res['blood_eta']} mins` *(Arrives {res['patient_eta'] - res['blood_eta']} mins before patient)*"
        )
elif not is_suppressed:
    st.info("🚑 **Standard Single-Track Dispatch:** 108 BLS Ambulance dispatched; surgical blood relay not required.")

# 108 Control Room Auto-Escalation Safeguard
if "amb_timeout" not in st.session_state:
    st.session_state["amb_timeout"] = False

st.sidebar.markdown("### ⏱️ 108 Control Room Auto-Escalation Safeguard")

if st.sidebar.button(
    "🚨 Simulate 20-Second Local Ambulance No-Response Timeout",
    key="sim_timeout_btn",
    use_container_width=True,
    disabled=st.session_state["amb_timeout"],
):
    st.session_state["amb_timeout"] = True
    st.rerun()

if st.sidebar.button(
    "🔄 Reset Simulation",
    key="reset_sim_btn",
    use_container_width=True,
    disabled=not st.session_state["amb_timeout"],
):
    st.session_state["amb_timeout"] = False
    st.rerun()

if st.session_state["amb_timeout"]:
    st.sidebar.error("🚨 **AUTO-ESCALATED:** Local 108 unit missed 20s SLA. Routed to State 108/112 Supervisor!")
else:
    st.sidebar.success("✅ **SLA Active:** Local 108 dispatch within 20s window.")
# -----------------------------------------------------------------------------
# 7. STAGE 3: HOSPITAL A ER PRE-ARRIVAL DIGITAL BRIEFING CARD
# -----------------------------------------------------------------------------
st.subheader("📋 Stage 3: Hospital A ER Pre-Arrival Digital Briefing Card")


if is_suppressed:
    st.info("No active trauma admission—ER trauma bays remain in standard standby mode.")

else:
    er_col1, er_col2 = st.columns(2)

    with er_col1:
        st.markdown(f"""
        <div class="er-trauma-card">
            <div class="card-eyebrow">HOSPITAL A · TRAUMA READINESS</div>
            <h3>🏥 Trauma Bay & Surgical Readiness</h3>
            <p><strong>Destination:</strong> {res['hospital_a']}</p>
            <p>• Trauma Bay 1 & OT-2: Pre-reserved and scrubbed</p>
            <p>• Specialist Paging: Trauma Surgeon & Rapid CT Radiologist alerted</p>
            <p><strong>Suspected Mechanism:</strong>
            {res['vehicle']} – {res['impact']}</p>
            <p><strong>Δv:</strong> {res['delta_v']} km/h |
            <strong>Peak:</strong> {res['peak_g']} G</p>
        </div>
        """, unsafe_allow_html=True)

    with er_col2:

        blood_line = (
            f"{res['blood_units_needed']} Units {res['blood_type']} "
            f"arriving via e-RaktKosh courier in {res['blood_eta']} mins"
            if res["blood_units_needed"] > 0
            else "Type & Screen on standby (No immediate blood relay needed)"
        )

        st.markdown(f"""
        <div class="er-handover-card">
            <div class="card-eyebrow">HOSPITAL A · DIGITAL HANDOVER</div>
            <h3>📲 Live Pre-Hospital Handover Packet</h3>
            <p><strong>Blood Bank Handover:</strong> {blood_line}</p>
            <p>• Zero-Registration Fast-Track:
            Digital ABHA/Emergency Trauma ID pre-generated</p>
            <p>• Live Telemetry Stream:
            Continuous vitals & ambulance GPS shared with ER desk</p>
            <p><strong>Admission Status:</strong> Pre-arrival briefing active</p>
        </div>
        """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 8. HONEST LIMITATIONS, FAILURE MODES & REAL-WORLD DEPLOYMENT PLAN
# -----------------------------------------------------------------------------
st.subheader("🔍 Prototype Scope, Honest Failure Modes & Real-World Deployment")

lim_col1, lim_col2 = st.columns(2)
with lim_col1:
    st.markdown("""
    <div class="glass-card-amber">
        <div class="card-eyebrow">Honest Prototype Status & Where It Fails</div>
        <ul style="margin: 0.4rem 0 0 1.1rem; font-size: 0.87rem; color: #1E293B; line-height: 1.55;">
            <li><b>Deterministic Threshold Engine (MVP):</b> Uses rule-based Δv & G-force severity bands (no fabricated ML accuracy claims); requires field calibration with real accelerometer crash logs.</li>
            <li><b>Zero-Tower RF Blackspots & Hardware Destruction:</b> While 4G/5G data drops are handled by our 160-byte 2G SMS fallback, a crash inside a complete cellular dead zone (zero 2G/GSM bars, e.g., tunnels or deep gorges) combined with immediate phone destruction cannot transmit without passing-vehicle corroboration.</li>
            <li><b>Two-Wheeler Rider Separation:</b> If a rider is thrown clear while the phone stays mounted on the bike, phone G-forces may under- or over-estimate bodily trauma.</li>
            <li><b>Rain & Night Cold-Chain Delays:</b> Heavy monsoon flooding or unlit rural highways can delay both ALS ambulances and e-RaktKosh blood couriers beyond nominal ETAs.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with lim_col2:
    st.markdown("""
    <div class="glass-card">
        <div class="card-eyebrow">Real-World Deployment & Post-Pilot Operations</div>
        <ul style="margin: 0.4rem 0 0 1.1rem; font-size: 0.87rem; color: #1E293B; line-height: 1.55;">
            <li><b>Primary Operators:</b> State 108/112 Emergency Management Centres, District e-RaktKosh Blood Banks, and Level-1 Trauma Hospital ER Desks.</li>
            <li><b>Post-Pilot Integration Requirements:</b> Webhook API onboarding into 108 Computer-Aided Dispatch (CAD) consoles, real-time e-RaktKosh stock API access, and bulk SMS gateway credits for 2G fallback.</li>
            <li><b>Credits & Open-Source Stack:</b> Built with Python, Streamlit, and Pandas; severity thresholds inspired by published Abbreviated Injury Scale (AIS) & NHTSA Δv crash-kinematics literature.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)