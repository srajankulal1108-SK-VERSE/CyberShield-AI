import streamlit as st
import cv2
import numpy as np
import re
import plotly.graph_objects as go
import json
from email import policy
from email.parser import BytesParser
from html import unescape
from urllib.parse import urlparse
from datetime import datetime
import phonenumbers
# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# CYBERSHIELD AI — ADVANCED FUTURISTIC DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>

/* ---------------- ROOT THEME ---------------- */

:root {
    --bg: #070B16;
    --panel: #101A2D;
    --panel2: #14223A;
    --cyan: #00D9FF;
    --blue: #367BFF;
    --purple: #A855F7;
    --green: #00E6A0;
    --text: #F1F5FF;
    --muted: #94A3B8;
}

/* ---------------- MAIN BACKGROUND ---------------- */

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%,
            rgba(0,217,255,0.10), transparent 35%),
        radial-gradient(ellipse at 90% 15%,
            rgba(168,85,247,0.10), transparent 35%),
        linear-gradient(135deg, #070B16, #0B1426, #080E1C);

    color: var(--text);
}

/* ---------------- PAGE LAYOUT ---------------- */

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* ---------------- TYPOGRAPHY ---------------- */

h1 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: var(--cyan) !important;
    font-weight: 700 !important;
}

p, li, label {
    color: #D5E2F5;
}

small, .stCaption {
    color: var(--muted) !important;
}

/* ---------------- ANIMATIONS ---------------- */

@keyframes pageReveal {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes gradientFlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes cyanGlow {
    0%, 100% {
        box-shadow: 0 0 8px rgba(0,217,255,0.08);
    }
    50% {
        box-shadow: 0 0 19px rgba(0,217,255,0.20);
    }
}

section.main > div {
    animation: pageReveal 0.65s ease both;
}

/* ---------------- SIDEBAR ---------------- */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0B1426,
        #080F1D
    ) !important;

    border-right: 1px solid rgba(0,217,255,0.22);
}

section[data-testid="stSidebar"] > div {
    background: transparent;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: var(--cyan) !important;
}

section[data-testid="stSidebar"] button {
    border-radius: 10px;
    transition: all 0.25s ease;
}

section[data-testid="stSidebar"] button:hover {
    background: rgba(0,217,255,0.12);
    transform: translateX(4px);
}

/* ---------------- BUTTONS ---------------- */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        110deg,
        #087DAF,
        #2563EB,
        #7544CF
    );

    background-size: 200% 200%;
    color: #FFFFFF !important;
    border: 1px solid rgba(0,217,255,0.35);
    border-radius: 11px;
    font-weight: 700;
    min-height: 43px;

    transition: all 0.3s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-position: 100% 50%;
    border-color: var(--cyan);
    box-shadow: 0 0 18px rgba(0,217,255,0.30);
    transform: translateY(-3px);
}

.stButton > button:active {
    transform: scale(0.97);
}

/* ---------------- INPUT FIELDS ---------------- */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #111D31 !important;
    color: #FFFFFF !important;
    border: 1px solid rgba(0,217,255,0.23) !important;
    border-radius: 10px !important;
    transition: all 0.25s ease;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 13px rgba(0,217,255,0.20) !important;
}

/* ---------------- SELECT BOXES ---------------- */

div[data-baseweb="select"] > div {
    background: #111D31;
    border-color: rgba(0,217,255,0.25);
    border-radius: 10px;
}

/* ---------------- METRIC CARDS ---------------- */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(20,34,58,0.95),
        rgba(12,22,40,0.95)
    );

    padding: 19px;
    border: 1px solid rgba(0,217,255,0.22);
    border-radius: 15px;

    animation: pageReveal 0.7s ease both;
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: var(--cyan);
    box-shadow: 0 8px 24px rgba(0,217,255,0.15);
}

div[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 800;
}

/* ---------------- CUSTOM FEATURE CARDS ---------------- */

.metric-card {
    min-height: 190px;
    height: auto;
    box-sizing: border-box;

    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;

    text-align: center;
    padding: 24px 17px;
    margin-bottom: 16px;

    background: linear-gradient(
        145deg,
        rgba(20,34,58,0.95),
        rgba(11,20,38,0.98)
    );

    border: 1px solid rgba(0,217,255,0.25);
    border-radius: 17px;

    animation: pageReveal 0.7s ease both;
    transition: all 0.35s ease;
}

.metric-card:hover {
    transform: translateY(-7px);
    border-color: var(--cyan);
    box-shadow: 0 12px 30px rgba(0,217,255,0.17);
}

.metric-card h2 {
    font-size: 34px;
    margin: 0 0 10px 0;
}

.metric-card h3 {
    color: var(--cyan) !important;
    font-size: 18px;
    margin: 0 0 9px 0;
}

.metric-card p {
    color: #B8C8DC;
    font-size: 14px;
    line-height: 1.6;
}

/* ---------------- RESULT CARDS ---------------- */

.result-card {
    background: linear-gradient(
        135deg,
        #14243C,
        #101A2D
    );

    border: 1px solid rgba(0,217,255,0.25);
    border-left: 4px solid var(--cyan);
    border-radius: 14px;
    padding: 20px;

    animation: pageReveal 0.6s ease both;
    transition: all 0.3s ease;
}

.result-card:hover {
    border-color: var(--cyan);
    box-shadow: 0 8px 24px rgba(0,217,255,0.13);
}

/* ---------------- ALERTS ---------------- */

div[data-testid="stAlert"] {
    border-radius: 12px;
    animation: pageReveal 0.5s ease both;
}

/* ---------------- EXPANDERS ---------------- */

details {
    background: rgba(16,26,45,0.75);
    border: 1px solid rgba(0,217,255,0.17);
    border-radius: 12px;
    transition: all 0.3s ease;
}

details[open] {
    border-color: rgba(0,217,255,0.55);
    box-shadow: 0 5px 20px rgba(0,217,255,0.08);
}

/* ---------------- TABS ---------------- */

button[data-baseweb="tab"] {
    color: #AFC1D8;
    transition: all 0.25s ease;
}

button[data-baseweb="tab"]:hover {
    color: var(--cyan) !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--cyan) !important;
    border-bottom-color: var(--cyan) !important;
}

/* ---------------- PROGRESS BAR ---------------- */

.stProgress > div > div > div {
    background: linear-gradient(
        90deg,
        #00D9FF,
        #367BFF,
        #A855F7
    );
    transition: width 0.5s ease;
}

/* ---------------- DATA TABLES ---------------- */

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(0,217,255,0.20);
    border-radius: 12px;
    overflow: hidden;
}

/* ---------------- DIVIDERS ---------------- */

hr {
    border-color: rgba(0,217,255,0.17);
}

/* ---------------- SCROLLBAR ---------------- */

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #080F1D;
}

::-webkit-scrollbar-thumb {
    background: #176A91;
    border-radius: 10px;
}

/* ---------------- RESPONSIVE MOBILE DESIGN ---------------- */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 0.8rem 2rem 0.8rem;
    }

    h1 {
        font-size: 1.8rem !important;
    }

    h2 {
        font-size: 1.35rem !important;
    }

    .metric-card {
        min-height: 155px;
        padding: 17px 12px;
    }

    div[data-testid="stMetric"] {
        padding: 13px;
    }
}

/* ---------------- ACCESSIBILITY ---------------- */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# END OF CYBERSHIELD AI DESIGN SYSTEM
# ==========================================================


# ---------------- HEADER ----------------

st.markdown("""
# 🛡️ CyberShield AI
### AI-Based Cyber Fraud Awareness and Detection System

Protect yourself from suspicious messages, unsafe website links
and online fraud.

**Think Before You Click • Check Before You Pay • Stay Protected**
""")

st.divider()

# ---------------- SIDEBAR ----------------

st.sidebar.title("🛡️ CyberShield AI")
st.sidebar.caption("Your Cyber Safety Assistant")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Message Checker",
        "Link Checker",
        "QR Code Checker",
        "Email Scanner",
        "Phone Number Checker",
        "UPI ID Checker",
        "Cyber Awareness"
    ]
)

st.sidebar.divider()

# ---------------- CYBERSHIELD INTELLIGENCE PANEL ----------------

from datetime import datetime

# Existing scan histories
message_history = st.session_state.get("message_history", [])
url_history = st.session_state.get("url_history", [])
upi_history = st.session_state.get("cybershield_upi_history", [])

# Calculate statistics
all_scans = message_history + url_history + upi_history

total_scans = len(all_scans)

threats_detected = sum(
    1 for item in all_scans
    if isinstance(item, dict) and any(
        word in str(
            item.get("Risk Level", item.get("Risk_Category", ""))
        ).upper()
        for word in ["HIGH", "CRITICAL"]
    )
)

# Daily cyber tips
cyber_tips = [
    "Never share your OTP or UPI PIN with anyone.",
    "Always verify links before clicking.",
    "Avoid downloading unknown APK files.",
    "Check the sender before trusting an email.",
    "Never share your banking password.",
    "Use two-factor authentication.",
    "Verify QR codes before making payments."
]

tip_index = datetime.now().timetuple().tm_yday % len(cyber_tips)
daily_tip = cyber_tips[tip_index]

# Sidebar Intelligence Panel
st.sidebar.markdown(f"""
<style>
.intel-panel {{
background: linear-gradient(145deg,#101c32,#101827);
border: 1px solid rgba(0,220,255,0.3);
border-radius: 14px;
padding: 15px;
margin-top: 12px;
box-shadow: 0 0 18px rgba(0,200,255,0.10);
}}

.intel-title {{
color: #35e0ef;
font-size: 16px;
font-weight: 700;
margin-bottom: 12px;
}}

.intel-label {{
color: #9aadc2;
font-size: 12px;
}}

.intel-value {{
color: #ffffff;
font-size: 25px;
font-weight: 700;
margin-top: 4px;
}}

.intel-tip {{
background: rgba(0,200,255,0.07);
border-left: 3px solid #26d9ed;
padding: 10px;
border-radius: 6px;
color: #d8e8f5;
font-size: 12px;
line-height: 1.6;
}}

.intel-footer {{
color: #71849b;
font-size: 10px;
text-align: center;
margin-top: 14px;
}}

</style>

<div class="intel-panel">
<div class="intel-title">🛡️ Security Intelligence</div>

<div style="color:#38dba1;font-size:12px;">
● SYSTEM ACTIVE
</div>

<hr style="border-color:#26394c;">

<div class="intel-label">TOTAL SCANS</div>
<div class="intel-value">{total_scans}</div>

<br>

<div class="intel-label">HIGH / CRITICAL THREATS</div>
<div class="intel-value" style="color:#ff6474;">
{threats_detected}
</div>

<hr style="border-color:#26394c;">

<div style="color:#36ddec;font-size:13px;font-weight:700;margin-bottom:8px;">
💡 DAILY CYBER TIP
</div>

<div class="intel-tip">
{daily_tip}
</div>

<div class="intel-footer">
CYBERSHIELD AI • VERSION 1.0
</div>
</div>
""", unsafe_allow_html=True)

# ---------------- END INTELLIGENCE PANEL ----------------


# ---------------- MESSAGE ANALYSIS ----------------

def analyze_message(message):

    text = message.lower()

    warning_signs = []

    patterns = {
        "Urgent action or threats": [
            "urgent", "immediately", "blocked",
            "suspended", "expire", "last warning",
            "within 24 hours"
        ],
        "Requests for sensitive information": [
            "otp", "password", "pin",
            "cvv", "bank details", "card details"
        ],
        "Suspicious payment requests": [
            "send money", "transfer money",
            "payment required", "collect request",
            "claim your prize", "processing fee"
        ],
        "Suspicious rewards or offers": [
            "free gift", "lottery", "won a prize",
            "cashback", "lucky winner", "reward"
        ],
        "Suspicious links": [
            "http://", "bit.ly", "tinyurl",
            "click here", "verify account"
        ],
        "Impersonation or authority claims": [
            "bank officer", "customer care",
            "police", "government official",
            "account department"
        ]
    }

    for category, keywords in patterns.items():
        found = [word for word in keywords if word in text]

        if found:
            warning_signs.append(
                (category, found)
            )

    return warning_signs


def get_message_level(warnings):

    if len(warnings) >= 3:
        return "HIGH RISK", "🔴"

    elif len(warnings) >= 1:
        return "SUSPICIOUS", "🟡"

    return "NO OBVIOUS WARNING SIGNS", "🟢"


# ---------------- URL ANALYSIS ----------------

def analyze_url(url):

    warnings = []

    try:
        cleaned_url = url.strip()

        if not cleaned_url:
            return None, "Please enter a website address."

        if not re.match(r"^https?://", cleaned_url, re.I):
            cleaned_url = "https://" + cleaned_url

        parsed = urlparse(cleaned_url)
        domain = parsed.hostname

        if not domain:
            return None, "Please enter a valid website address."

        if parsed.scheme != "https":
            warnings.append(
                "The link does not use HTTPS encryption."
            )

        if "@" in parsed.netloc:
            warnings.append(
                "The URL contains an @ symbol, which can hide the actual destination."
            )

        if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
            warnings.append(
                "The website uses an IP address instead of a normal domain name."
            )

        if domain.startswith("xn--"):
            warnings.append(
                "The domain contains an internationalized encoding that needs careful checking."
            )

        if len(domain) > 35:
            warnings.append(
                "The domain name is unusually long."
            )

        if "-" in domain:
            warnings.append(
                "The domain contains hyphens. This is worth checking but does not prove fraud."
            )

        if len(domain.split(".")) > 4:
            warnings.append(
                "The domain contains several subdomains."
            )

        suspicious_words = [
            "login", "verify", "secure", "update",
            "account", "banking", "gift", "prize",
            "free", "wallet"
        ]

        found_words = [
            word for word in suspicious_words
            if word in domain.lower()
        ]

        if found_words:
            warnings.append(
                "The domain contains sensitive or promotional keywords: "
                + ", ".join(found_words)
            )

        if len(parsed.path) > 70:
            warnings.append(
                "The website address has an unusually long path."
            )

        return warnings, None

    except Exception:
        return None, "Unable to analyse this address."



# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    # DASHBOARD INTRODUCTION
    st.markdown("""
    <div class="cs-hero">
        <div class="cs-hero-tag">🛡 CYBERSECURITY COMMAND CENTRE</div>
        <h1>CyberShield AI Dashboard</h1>
        <p>Monitor security checks, review risk indicators and stay
        protected against possible online fraud.</p>
        <div class="cs-hero-footer">
            THINK BEFORE YOU CLICK &nbsp; • &nbsp;
            CHECK BEFORE YOU PAY &nbsp; • &nbsp;
            STAY PROTECTED
        </div>
    </div>
    """, unsafe_allow_html=True)

    # DASHBOARD DESIGN
    st.markdown("""
    <style>
    .cs-hero {
        padding: 28px;
        border-radius: 20px;
        background: linear-gradient(120deg, #102b49, #153d61, #172b50);
        border: 1px solid rgba(34,211,238,0.35);
        box-shadow: 0 8px 30px rgba(0,0,0,0.20);
        margin-bottom: 25px;
    }

    .cs-hero-tag {
        color: #22d3ee;
        font-size: 12px;
        font-weight: 800;
        letter-spacing: 2px;
    }

    .cs-hero h1 {
        color: #ffffff !important;
        font-size: 34px;
        margin: 12px 0;
    }

    .cs-hero p {
        color: #d5e5f5;
        font-size: 15px;
    }

    .cs-hero-footer {
        color: #22d3ee;
        font-size: 11px;
        font-weight: 800;
        margin-top: 20px;
        letter-spacing: 1px;
    }

    .cs-stat {
        background: linear-gradient(145deg, #102b49, #14243e);
        border: 1px solid rgba(34,211,238,0.25);
        border-radius: 16px;
        padding: 20px;
        min-height: 125px;
        margin-bottom: 12px;
        transition: 0.25s ease;
    }

    .cs-stat:hover {
        border-color: #22d3ee;
        transform: translateY(-4px);
        box-shadow: 0 8px 25px rgba(34,211,238,0.13);
    }

    .cs-stat-label {
        color: #a9c5df;
        font-size: 13px;
        font-weight: 600;
    }

    .cs-stat-value {
        color: #ffffff;
        font-size: 32px;
        font-weight: 800;
        margin-top: 12px;
    }

    .cs-risk {
        background: #10243b;
        border-radius: 14px;
        padding: 17px;
        border: 1px solid rgba(255,255,255,0.09);
        margin-bottom: 12px;
    }

    .cs-risk-title {
        font-size: 14px;
        font-weight: 700;
        color: #dceafa;
    }

    .cs-risk-value {
        font-size: 28px;
        font-weight: 800;
        margin-top: 8px;
    }

    .cs-feature {
        background: linear-gradient(145deg, #102b49, #14243e);
        border: 1px solid rgba(34,211,238,0.20);
        border-radius: 16px;
        padding: 20px;
        min-height: 165px;
        margin-bottom: 15px;
        transition: 0.25s ease;
    }

    .cs-feature:hover {
        transform: translateY(-4px);
        border-color: #22d3ee;
        box-shadow: 0 8px 22px rgba(34,211,238,0.12);
    }

    .cs-feature-icon {
        font-size: 27px;
    }

    .cs-feature-title {
        color: #22d3ee;
        font-size: 17px;
        font-weight: 800;
        margin: 12px 0 8px 0;
    }

    .cs-feature-desc {
        color: #c5d8eb;
        font-size: 13px;
        line-height: 1.6;
    }
    </style>
    """, unsafe_allow_html=True)

    # GET DETECTION HISTORY
    message_history = st.session_state.get("message_history", [])
    url_history = st.session_state.get("url_history", [])
    upi_history = st.session_state.get("cybershield_upi_history", [])

    # CALCULATE STATISTICS
    total_messages = len(message_history)
    total_websites = len(url_history)
    total_upi_checks = len(upi_history)

    total_checks = (
        total_messages
        + total_websites
        + total_upi_checks
    )

    all_history = (
        message_history
        + url_history
        + upi_history
    )

    high_risk = 0
    medium_risk = 0
    low_risk = 0

    for item in all_history:

        if not isinstance(item, dict):
            continue

        risk = str(
            item.get(
                "Risk Level",
                item.get("Risk_Category", "")
            )
        ).upper().replace("_", " ").strip()

        if "HIGH" in risk:
            high_risk += 1

        elif "MEDIUM" in risk:
            medium_risk += 1

        elif "LOW" in risk:
            low_risk += 1

    # DETECTION STATISTICS
    st.markdown("## 📊 Detection Statistics")

    col1, col2, col3, col4 = st.columns(4)

    statistics = [
        ("📩", "Messages Checked", total_messages),
        ("🌐", "Websites Checked", total_websites),
        ("💳", "UPI Checks", total_upi_checks),
        ("🛡️", "Total Checks", total_checks)
    ]

    for column, stat in zip(
        [col1, col2, col3, col4],
        statistics
    ):

        icon, label, value = stat

        with column:
            st.markdown(
                f"""
                <div class="cs-stat">
                    <div class="cs-stat-label">{icon} {label}</div>
                    <div class="cs-stat-value">{value:,}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # RISK SUMMARY
    st.markdown("## 🚨 Risk Detection Summary")

    risk_col1, risk_col2, risk_col3 = st.columns(3)

    risk_data = [
        (risk_col1, "🔴 HIGH RISK", high_risk, "#ff5555"),
        (risk_col2, "🟠 MEDIUM RISK", medium_risk, "#ffad42"),
        (risk_col3, "🟢 LOW RISK", low_risk, "#20d6a2")
    ]

    for column, label, value, color in risk_data:

        with column:
            st.markdown(
                f"""
                <div class="cs-risk">
                    <div class="cs-risk-title">{label}</div>
                    <div class="cs-risk-value" style="color:{color}">
                        {value:,}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    # FRAUD DETECTION CHART
    st.markdown("## 📈 Fraud Detection Overview")

    if total_checks > 0:

        chart_col, summary_col = st.columns([1.4, 1])

        with chart_col:

            fig = go.Figure(
                data=[
                    go.Pie(
                        labels=[
                            "High Risk",
                            "Medium Risk",
                            "Low Risk"
                        ],
                        values=[
                            high_risk,
                            medium_risk,
                            low_risk
                        ],
                        hole=0.62,
                        marker=dict(
                            colors=[
                                "#ff5555",
                                "#ffad42",
                                "#20d6a2"
                            ],
                            line=dict(
                                color="#10243b",
                                width=3
                            )
                        ),
                        textinfo="label+percent",
                        textfont=dict(size=12),
                        hovertemplate=(
                            "%{label}<br>"
                            "Checks: %{value}<br>"
                            "Percentage: %{percent}"
                            "<extra></extra>"
                        )
                    )
                ]
            )

            fig.update_layout(
                height=390,
                template="plotly_dark",
                showlegend=True,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                annotations=[
                    dict(
                        text=f"<b>{total_checks:,}</b><br>Total Checks",
                        x=0.5,
                        y=0.5,
                        font=dict(size=19, color="white"),
                        showarrow=False
                    )
                ],
                margin=dict(t=25, b=25, l=10, r=10)
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with summary_col:

            st.markdown("### Security Overview")

            suspicious = high_risk + medium_risk

            if total_checks > 0:
                suspicious_percentage = (
                    suspicious / total_checks
                ) * 100
            else:
                suspicious_percentage = 0

            st.markdown(
                f"""
                <div class="cs-risk">
                    <div class="cs-risk-title">Total Suspicious Indicators</div>
                    <div class="cs-risk-value" style="color:#ffad42">
                        {suspicious:,}
                    </div>
                    <p style="color:#a9c5df;font-size:13px">
                        High-risk and medium-risk records combined.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.metric(
                "Suspicious Indicators (%)",
                f"{suspicious_percentage:.1f}%"
            )

            st.progress(
                min(suspicious_percentage / 100, 1.0)
            )

            st.caption(
                "This percentage is based on recorded risk categories, "
                "not independently verified fraud."
            )

    else:

        st.info(
            "No detection records available yet. "
            "Use the security tools to generate statistics."
        )

    # ALL SECURITY TOOLS
    st.markdown("## 🔐 All CyberShield AI Security Tools")

    st.caption(
        "Explore the available tools to identify possible cyber fraud warning signs."
    )

    dashboard_features = [
        (
            "📩",
            "Message Checker",
            "Analyse suspicious SMS and WhatsApp messages."
        ),
        (
            "🔗",
            "Link Checker",
            "Inspect website URLs for suspicious patterns."
        ),
        (
            "📷",
            "QR Code Checker",
            "Scan QR codes and examine their decoded links."
        ),
        (
            "📧",
            "Email Scanner",
            "Examine suspicious emails for possible fraud indicators."
        ),
        (
            "📱",
            "Phone Number Checker",
            "Check phone number formats and suspicious caller behaviour."
        ),
        (
            "💳",
            "UPI ID Checker",
            "Analyse UPI ID formats and suspicious patterns."
        ),
        (
            "🛡️",
            "Cyber Awareness",
            "Learn about online fraud prevention and cyber safety."
        )
    ]

    for start in range(0, len(dashboard_features), 3):

        feature_columns = st.columns(3)

        for column, feature in zip(
            feature_columns,
            dashboard_features[start:start + 3]
        ):

            icon, title, description = feature

            with column:

                st.markdown(
                    f"""
                    <div class="cs-feature">
                        <div class="cs-feature-icon">{icon}</div>
                        <div class="cs-feature-title">{title}</div>
                        <div class="cs-feature-desc">{description}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.caption(
        "Use the application sidebar to open each security tool."
    )

    # QUICK SECURITY TIPS
    st.markdown("## ⚡ Quick Security Tips")

    tip_col1, tip_col2 = st.columns(2)

    with tip_col1:

        st.success(
            "🔐 Never share your OTP, UPI PIN or banking password."
        )

        st.info(
            "🔍 Always verify payment requests before approving transactions."
        )

    with tip_col2:

        st.warning(
            "🔗 Avoid clicking unknown links received through messages."
        )

        st.info(
            "📱 Never install remote-access apps at the request of unknown callers."
        )

    # HOW CYBERSHIELD AI WORKS
    st.markdown("## ⚙️ How CyberShield AI Works")

    with st.container(border=True):

        st.markdown("""
        **01 — Enter:** Submit a suspicious message, website,
        phone number or UPI ID.

        **02 — Analyse:** The selected security tool examines
        available information and warning patterns.

        **03 — Detect:** The system identifies possible
        suspicious indicators.

        **04 — Assess:** It calculates an explainable
        risk assessment where supported.

        **05 — Protect:** It displays findings and provides
        appropriate safety recommendations.
        """)

    # SECURITY DISCLAIMER
    st.caption(
        "CyberShield AI is an educational cyber fraud awareness "
        "and detection prototype. Risk scores are not proof of fraud. "
        "Detection results depend on available evidence and implemented checks."
    )



# ---------------- MESSAGE CHECKER ----------------

elif page == "Message Checker":

    st.subheader("📩 Suspicious Message Detection")

    st.write(
        "Paste an SMS, WhatsApp message or other text "
        "to inspect possible fraud warning signs." 
    )

    # Initialize detection history
    if "message_history" not in st.session_state:
        st.session_state.message_history = []

    message = st.text_area(
        "Enter your message",
        placeholder="Example: Your bank account will be blocked. Share your OTP immediately...",
        height=150
    )

    if st.button("🔍 Analyse Message"):

        if not message.strip():

            st.warning("Please enter a message first.")

        else:

            warnings = analyze_message(message)

            level, icon = get_message_level(warnings)

            # Calculate fraud risk score
            if level == "HIGH RISK":

                risk_score = min(100, 75 + max(0, len(warnings) - 1) * 5)

            elif level == "SUSPICIOUS":

                risk_score = min(74, 35 + max(0, len(warnings) - 1) * 10)

            else:

                risk_score = 10 if not warnings else 25

            # Determine risk category
            if risk_score >= 70:

                risk_category = "HIGH RISK"

            elif risk_score >= 30:

                risk_category = "MEDIUM RISK"

            else:

                risk_category = "LOW RISK"

            st.divider()

            st.subheader("📊 Analysis Results")

            # Display existing detection result
            if level == "HIGH RISK":

                st.error(f"{icon} {level}")

            elif level == "SUSPICIOUS":

                st.warning(f"{icon} {level}")

            else:

                st.success(f"{icon} {level}")

            # Display risk score
            st.markdown("### 🎯 Fraud Risk Score")

            st.metric(
                label="Risk Score",
                value=f"{risk_score}/100"
            )

            st.progress(risk_score / 100)

            if risk_category == "HIGH RISK":

                st.error("🔴 HIGH RISK - Potential fraud detected!")

            elif risk_category == "MEDIUM RISK":

                st.warning("🟠 MEDIUM RISK - Be careful!")

            else:

                st.success("🟢 LOW RISK - No major warning patterns detected.")

            # Display warning signs
            if warnings:

                st.markdown("### ⚠️ Warning Signs Detected")

                for category, keywords in warnings:

                    st.markdown(f"**⚠️ {category}**")

                    st.write(
                        "Matched terms: " + ", ".join(keywords)
                    )

            else:

                st.info(
                    "No obvious warning patterns were detected. "
                    "This does not guarantee that the message is safe."
                )

            # Safety recommendations
            st.markdown("### 🛡️ Safety Recommendations")

            st.write("""
            - Never share OTPs or passwords.
            - Verify the sender through official channels.
            - Do not make payments under pressure.
            - Avoid clicking unknown links.
            - Never share banking details with strangers.
            """)

            # Save detection history
            st.session_state.message_history.append({

                "Message": message[:80],

                "Risk Score": risk_score,

                "Risk Level": risk_category,

                "Warnings": len(warnings)

            })

            # Keep latest 10 records
            st.session_state.message_history = (
                st.session_state.message_history[-10:]
            )

    # Detection history
    st.divider()

    st.subheader("📜 Message Detection History")

    if st.session_state.message_history:

        st.dataframe(
            st.session_state.message_history,
            use_container_width=True
        )

    else:

        st.info("No message detection history available yet.")
# ---------------- LINK CHECKER ----------------

elif page == "Link Checker":

    st.subheader("🔗 Suspicious Website Link Checker")

    st.write(
        "Enter a website address to inspect possible "
        "fraud and phishing warning signs."
    )

    if "url_history" not in st.session_state:
        st.session_state.url_history = []

    url = st.text_input(
        "Website URL",
        placeholder="https://example.com"
    )

    if st.button("🔍 Check Website"):

        warnings, error = analyze_url(url)

        if error:

            st.error(error)

        else:

            parsed_url = urlparse(
                url if "://" in url else "https://" + url
            )

            hostname = parsed_url.hostname or ""

            shortened_domains = [
                "bit.ly",
                "tinyurl.com",
                "t.co",
                "shorturl.at",
                "is.gd",
                "cutt.ly"
            ]

            is_shortened = hostname.lower() in shortened_domains

            # Calculate risk score
            risk_score = min(len(warnings) * 15, 75)

            if is_shortened:
                risk_score += 20

            risk_score = min(risk_score, 100)

            # Risk classification
            if risk_score >= 70:

                risk_level = "HIGH RISK"

            elif risk_score >= 30:

                risk_level = "MEDIUM RISK"

            else:

                risk_level = "LOW RISK"

            # Display results
            st.divider()

            st.subheader("📊 Link Analysis Results")

            st.metric(
                "Website Risk Score",
                f"{risk_score}/100"
            )

            st.progress(risk_score / 100)

            if risk_level == "HIGH RISK":

                st.error(
                    "🔴 HIGH RISK - Suspicious website indicators detected!"
                )

            elif risk_level == "MEDIUM RISK":

                st.warning(
                    "🟠 MEDIUM RISK - Check this website carefully."
                )

            else:

                st.success(
                    "🟢 LOW RISK - Few basic warning signs detected."
                )

            # Security indicators
            st.markdown("### 🔍 Security Indicators")

            if is_shortened:

                st.warning("⚠️ Shortened URL detected.")

            if re.match(
                r"^\d{1,3}(\.\d{1,3}){3}$",
                hostname
            ):

                st.warning(
                    "⚠️ Website uses an IP address instead of a domain name."
                )

            if parsed_url.scheme.lower() == "https":

                st.success("🔒 HTTPS connection detected.")

            else:

                st.warning("⚠️ HTTPS is not used.")

            if "@" in url:

                st.warning("⚠️ URL contains an @ symbol.")

            # Detected warnings
            if warnings:

                st.markdown("### ⚠️ Detected Warning Signs")

                for warning in warnings:

                    st.write("⚠️ " + warning)

            else:

                st.info(
                    "No basic URL warning patterns were identified."
                )

            # Recommendations
            st.markdown("### 🛡️ Safety Recommendations")

            st.write("""
            - Verify the official website domain.
            - Avoid clicking unknown shortened links.
            - Never enter OTPs or passwords on suspicious websites.
            - Check website spelling carefully.
            - HTTPS alone does not guarantee website safety.
            """)

            # Save history
            st.session_state.url_history.append({

                "Website": url[:80],
                "Risk Score": risk_score,
                "Risk Level": risk_level,
                "Warnings": len(warnings)

            })

            st.session_state.url_history = (
                st.session_state.url_history[-10:]
            )

    # Website detection history
    st.divider()

    st.subheader("📜 Website Detection History")

    if st.session_state.url_history:

        st.dataframe(
            st.session_state.url_history,
            use_container_width=True
        )

    else:

        st.info("No website detection history available yet.")

    st.info("""
    Important: This checker performs basic pattern analysis.
    It does not visit the website or guarantee that a website is safe.
    HTTPS does not guarantee that a website is trustworthy.
    """)
 # ---------------- QR CODE CHECKER ----------------

elif page == "QR Code Checker":

    st.subheader("📷 QR Code Checker")

    st.write(
        "Upload a QR code image to decode its contents "
        "and inspect possible URL warning signs."
    )

    uploaded_file = st.file_uploader(
        "Upload a QR code image",
        type=["png", "jpg", "jpeg", "bmp", "webp"],
        key="qr_code_upload"
    )

    if uploaded_file is not None:

        # Read the uploaded image using OpenCV
        image_bytes = uploaded_file.getvalue()
        image_array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        if image is None:

            st.error("Unable to read this image. Please try another image.")

        else:

            detector = cv2.QRCodeDetector()
            decoded_text, points, _ = detector.detectAndDecode(image)

            if not decoded_text:

                st.warning(
                    "No readable QR code was detected. "
                    "Try a clearer, well-lit image."
                )

            else:

                st.success("QR code decoded successfully.")

                st.markdown("### Extracted Content")
                st.code(decoded_text)

                # Detect whether the decoded content is a URL
                parsed_content = urlparse(decoded_text)

                is_url = (
                    parsed_content.scheme.lower() in ("http", "https")
                    and bool(parsed_content.hostname)
                )

                if is_url:

                    st.markdown("### 🔍 URL Risk Analysis")

                    warnings, error = analyze_url(decoded_text)

                    if error:

                        st.error(error)

                    else:

                        risk_score = min(len(warnings) * 20, 100)

                        # Add extra checks for suspicious URL patterns
                        parsed_url = urlparse(decoded_text)
                        hostname = (parsed_url.hostname or "").lower()
                        path_and_query = (
                            parsed_url.path + " " + parsed_url.query
                        ).lower()

                        if parsed_url.scheme.lower() == "http":
                            risk_score += 20

                        if re.search(r"\d+\.\d+\.\d+\.\d+", hostname):
                            risk_score += 30

                        if any(word in path_and_query for word in [
                            "login", "verify", "password", "account"
                        ]):
                            risk_score += 20

                        risk_score = min(risk_score, 100)

                        if risk_score >= 60:
                            risk_level = "HIGH RISK"
                            st.error("🔴 HIGH RISK")
                        elif risk_score >= 20:
                            risk_level = "MEDIUM RISK"
                            st.warning("🟠 MEDIUM RISK")
                        else:
                            risk_level = "LOW RISK"
                            st.success("🟢 LOW RISK")

                        st.write(f"Risk score: {risk_score}/100")

                        if warnings:

                            st.markdown("#### Warning Signs")

                            for warning in warnings:
                                st.write(f"⚠️ {warning}")

                        else:

                            st.info(
                                "No basic URL warning patterns were found. "
                                "This does not guarantee the URL is safe."
                            )

                else:

                    st.info(
                        "This QR code contains text rather than a "
                        "recognised HTTP or HTTPS URL. Do not trust "
                        "payment instructions or sensitive requests "
                        "just because they were encoded in a QR code."
                    )

    st.caption(
        "Safety note: This checker does not open decoded links. "
        "Its local URL analysis cannot guarantee that a link is safe."
    )  
# ------------------ Email scanner --------------------
elif page == "Email Scanner":
    attachment_names=[]

    import json
    import ipaddress
    from email import policy
    from email.parser import BytesParser
    from html import unescape
    from urllib.parse import urlparse, unquote
    from datetime import datetime
    import hashlib

    st.subheader("📧 CyberShield AI — Email Security Scanner")
    st.write(
        "Analyze email content for common phishing, impersonation, "
        "suspicious links, and attachment warning signs."
    )

    # ---------------- SESSION HISTORY ----------------

    if "email_scan_history" not in st.session_state:
        st.session_state.email_scan_history = []

    # ---------------- EMAIL INPUT ----------------

    input_method = st.radio(
        "Choose email input method",
        ["Paste Email", "Upload .eml File"],
        horizontal=True,
        key="email_input_method"
    )

    sender = ""
    display_name = ""
    reply_to = ""
    subject = ""
    body = ""
    raw_email = ""

    if input_method == "Paste Email":

        sender = st.text_input(
            "Sender email address",
            placeholder="sender@example.com",
            key="email_sender"
        )

        display_name = st.text_input(
            "Sender display name (optional)",
            placeholder="Example Support Team",
            key="email_display_name"
        )

        reply_to = st.text_input(
            "Reply-To address (optional)",
            placeholder="reply@example.com",
            key="email_reply_to"
        )

        subject = st.text_input(
            "Email subject",
            placeholder="Your account needs attention",
            key="email_subject"
        )

        body = st.text_area(
            "Email body",
            placeholder="Paste the complete email message here...",
            height=240,
            key="email_body"
        )

    else:

        uploaded_email = st.file_uploader(
            "Upload a saved email (.eml)",
            type=["eml"],
            key="email_eml_upload"
        )

        if uploaded_email is not None:
            try:
                message = BytesParser(
                    policy=policy.default
                ).parsebytes(uploaded_email.getvalue())

                sender = str(message.get("From", ""))
                display_name = sender
                reply_to = str(message.get("Reply-To", ""))
                subject = str(message.get("Subject", ""))

                body_parts = []
                attachment_names = []

                for part in message.walk():
                    filename = part.get_filename()

                    if filename:
                        attachment_names.append(str(filename))

                    if part.get_content_disposition() == "attachment":
                        continue

                    content_type = part.get_content_type()

                    if content_type in ("text/plain", "text/html"):
                        try:
                            content = part.get_content()
                            if isinstance(content, str):
                                body_parts.append(content)
                        except Exception:
                            pass

                body = "\n".join(body_parts)
                raw_email = uploaded_email.getvalue().decode(
                    "utf-8", errors="replace"
                )

                st.success("Email file loaded.")

                with st.expander("View imported email details"):
                    st.write("**From:**", sender)
                    st.write("**Reply-To:**", reply_to or "Not supplied")
                    st.write("**Subject:**", subject)
                    st.write("**Attachments:**", len(attachment_names))

            except Exception as exc:
                st.error(f"Could not parse this email file: {exc}")
                attachment_names = []

        else:
            attachment_names = []

    # ---------------- SCAN ENGINE ----------------

    if st.button(
        "🔍 Scan Email for Threats",
        type="primary",
        key="run_email_scan"
    ):

        if not any([
            sender.strip(),
            subject.strip(),
            body.strip(),
            raw_email.strip()
        ]):
            st.warning("Enter or upload an email before scanning.")

        else:

            warnings = []
            points = 0

            combined = unescape(
                f"{display_name}\n{sender}\n{reply_to}\n"
                f"{subject}\n{body}"
            )

            text = combined.lower()

            # 1. Urgency and pressure
            urgency_patterns = [
                r"\bact now\b",
                r"\bimmediate action\b",
                r"\baccount (?:suspended|locked|disabled)\b",
                r"\bwithin \d+ hours?\b",
                r"\bfinal warning\b",
                r"\burgent(?:ly)?\b",
                r"\bexpires today\b"
            ]

            urgency_matches = [
                pattern for pattern in urgency_patterns
                if re.search(pattern, text)
            ]

            if urgency_matches:
                warnings.append({
                    "severity": "Medium",
                    "points": 15,
                    "reason": "Urgent or pressuring language",
                    "details": "The message uses urgency that may pressure "
                               "the recipient into acting without checking."
                })
                points += 15

            # 2. Password and authentication requests
            credential_patterns = [
                r"\benter your password\b",
                r"\bshare your otp\b",
                r"\bconfirm your password\b",
                r"\bverify your account\b",
                r"\bprovide your credentials\b",
                r"\breset your password\b",
                r"\bbanking details\b"
            ]

            if any(re.search(p, text) for p in credential_patterns):
                warnings.append({
                    "severity": "High",
                    "points": 25,
                    "reason": "Sensitive information request",
                    "details": "The message mentions account verification "
                               "or sensitive information. Verify independently "
                               "before sharing anything."
                })
                points += 25

            # 3. Suspicious financial promises
            money_patterns = [
                r"\bclaim your prize\b",
                r"\byou have won\b",
                r"\bfree reward\b",
                r"\bguaranteed profit\b",
                r"\btransfer money\b",
                r"\bpay (?:a )?(?:fee|tax) to receive\b"
            ]

            if any(re.search(p, text) for p in money_patterns):
                warnings.append({
                    "severity": "High",
                    "points": 20,
                    "reason": "Suspicious financial or reward language",
                    "details": "Unexpected rewards, payments, or profit "
                               "promises can be used in scams."
                })
                points += 20

            # 4. Sender and Reply-To mismatch
            def extract_address(value):
                match = re.search(
                    r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}",
                    value,
                    re.IGNORECASE
                )
                return match.group(0).lower() if match else ""

            sender_address = extract_address(sender)
            reply_address = extract_address(reply_to)

            if sender.strip() and not sender_address:
                warnings.append({
                    "severity": "Medium",
                    "points": 10,
                    "reason": "Sender address format is unusual",
                    "details": "A valid-looking sender address could not "
                               "be extracted. Check the original email."
                })
                points += 10

            if sender_address and reply_address:
                sender_domain = sender_address.rsplit("@", 1)[1]
                reply_domain = reply_address.rsplit("@", 1)[1]

                if sender_domain != reply_domain:
                    warnings.append({
                        "severity": "High",
                        "points": 25,
                        "reason": "Sender and Reply-To domains differ",
                        "details": "Replies may go to a different domain. "
                                   "This can be legitimate, but deserves review."
                    })
                    points += 25

            # 5. Links
            links = list(dict.fromkeys(
                re.findall(r'https?://[^\s<>"\']+', combined, re.IGNORECASE)
            ))

            shorteners = {
                "bit.ly", "tinyurl.com", "t.co", "is.gd",
                "cutt.ly", "rb.gy", "ow.ly"
            }

            link_results = []

            for link in links:
                clean_link = link.rstrip(".,);]!?")
                parsed = urlparse(clean_link)
                host = (parsed.hostname or "").lower()
                link_warnings = []

                if parsed.scheme.lower() != "https":
                    link_warnings.append("Not using HTTPS")

                if host in shorteners:
                    link_warnings.append("Shortened URL hides destination")

                if "@" in parsed.netloc:
                    link_warnings.append("URL contains an @ symbol")

                try:
                    ipaddress.ip_address(host)
                    link_warnings.append("URL uses an IP address")
                except ValueError:
                    pass

                if host.startswith("xn--") or ".xn--" in host:
                    link_warnings.append("Internationalized domain needs review")

                if len(host) > 45:
                    link_warnings.append("Unusually long hostname")

                if link_warnings:
                    warnings.append({
                        "severity": "Medium",
                        "points": 15,
                        "reason": f"Suspicious URL pattern: {host}",
                        "details": "; ".join(link_warnings)
                    })
                    points += 15

                link_results.append({
                    "url": clean_link,
                    "hostname": host,
                    "warnings": link_warnings
                })

            # 6. Attachment filename review
            dangerous_extensions = {
                ".exe", ".scr", ".bat", ".cmd", ".com",
                ".js", ".vbs", ".ps1", ".hta", ".msi",
                ".jar", ".iso", ".lnk"
            }

            for filename in attachment_names:
                if any(
                    filename.lower().endswith(ext)
                    for ext in dangerous_extensions
                ):
                    warnings.append({
                        "severity": "High",
                        "points": 25,
                        "reason": f"Potentially dangerous attachment: {filename}",
                        "details": "This file extension can execute code "
                                   "or be abused. Do not open it unless verified."
                    })
                    points += 25

            # 7. Email header visibility
            if raw_email:
                if not re.search(
                    r"(?im)^authentication-results\s*:",
                    raw_email
                ):
                    warnings.append({
                        "severity": "Info",
                        "points": 0,
                        "reason": "Authentication results not visible",
                        "details": "SPF, DKIM and DMARC cannot be confirmed "
                                   "from the available parsed information."
                    })

            # ---------------- RISK SCORE ----------------

            # FINAL RISK SCORE

            score = min(points, 100)

            if score >= 60:
                level = "HIGH RISK"
            elif score >= 25:
                level = "MEDIUM RISK"
            else:
                level = "LOW RISK"

            # Display results
            st.subheader("Email Risk Assessment")

            st.metric("Risk Score", f"{score}/100")
            st.warning(f"Risk Level: {level}")

            st.progress(score / 100)

            st.write("Total Detection Points:", points)
            # Save report in session history
            report = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "sender": sender,
                "subject": subject,
                "risk_score": score,
                "risk_level": level,
                "warnings": warnings,
                "links": link_results,
                "attachment_names": attachment_names
            }

            st.session_state.email_scan_history.insert(0, report)
            st.session_state.email_scan_history = (
                st.session_state.email_scan_history[:20]
            )

            st.session_state.email_latest_report = report

    # ---------------- RESULTS ----------------

    report = st.session_state.get("email_latest_report")

    if report:

        st.divider()
        st.markdown("### 📊 Email Scan Results")

        col1, col2, col3 = st.columns(3)

        col1.metric("Risk Score", f"{report['risk_score']}/100")
        col2.metric("Risk Level", report["risk_level"])
        col3.metric("Warning Count", len([
            w for w in report["warnings"]
            if w["points"] > 0
        ]))

        if report["risk_level"] == "HIGH RISK":
            st.error("🔴 High risk indicators detected.")
        elif report["risk_level"] == "MEDIUM RISK":
            st.warning("🟠 Review this email carefully.")
        else:
            st.success("🟢 Few configured risk indicators were detected.")

        st.progress(report["risk_score"] / 100)

        st.markdown("#### ⚠️ Findings")

        if report["warnings"]:
            for item in report["warnings"]:
                with st.expander(
                    f"{item['severity']}: {item['reason']}"
                ):
                    st.write(item["details"])
                    st.write(f"Score contribution: +{item['points']}")
        else:
            st.info("No configured warning patterns were detected.")

        st.markdown("#### 🔗 Extracted Links")

        if report["links"]:
            for item in report["links"]:
                st.code(item["url"])
                if item["warnings"]:
                    st.warning(", ".join(item["warnings"]))
                else:
                    st.caption("No configured URL warning pattern detected.")
        else:
            st.write("No HTTP or HTTPS links found.")

        st.markdown("#### 🛡️ Recommended Actions")

        if report["risk_score"] >= 60:
            st.write("- Do not click links or open attachments.")
            st.write("- Verify the sender through an independent channel.")
            st.write("- Report the message to your email provider or security team.")
        elif report["risk_score"] >= 25:
            st.write("- Check the sender and reply address carefully.")
            st.write("- Navigate to official websites manually instead of using email links.")
            st.write("- Avoid sharing passwords, OTPs, or financial details.")
        else:
            st.write("- Remain cautious with unexpected requests.")
            st.write("- A low score does not prove that the email is genuine.")

        # ---------------- DOWNLOAD REPORT ----------------

        st.download_button(
            "⬇️ Download JSON Report",
            data=json.dumps(report, indent=2),
            file_name="cybershield_email_scan_report.json",
            mime="application/json",
            key="download_email_report"
        )

    # ---------------- SCAN HISTORY ----------------

    st.divider()
    st.markdown("### 🕘 Email Scan History")

    history = st.session_state.email_scan_history

    if history:
        for index, item in enumerate(history):
            with st.expander(
                f"{item['timestamp']} — {item['risk_level']} "
                f"({item['risk_score']}/100)"
            ):
                st.write("**Sender:**", item["sender"] or "Not provided")
                st.write("**Subject:**", item["subject"] or "Not provided")
                st.write("**Findings:**", len(item["warnings"]))
    else:
        st.info("No email scans recorded in this session.")

    if history and st.button(
        "🗑️ Clear Email Scan History",
        key="clear_email_history"
    ):
        st.session_state.email_scan_history = []
        st.session_state.pop("email_latest_report", None)
        st.rerun()

    st.caption(
        "Rule-based analysis only. This tool does not execute attachments, "
        "open URLs, verify sender identity, or independently authenticate "
        "SPF/DKIM/DMARC. Scores are indicators, not proof of maliciousness."
    )
#------------------phonenumberchecker-------------------
elif page == "Phone Number Checker":

    import re
    import json
    from datetime import datetime

    import phonenumbers
    from phonenumbers import (
        NumberParseException,
        PhoneNumberFormat,
        PhoneNumberType,
        number_type,
        is_valid_number,
        is_possible_number,
        region_code_for_number,
        carrier
    )

    # ==========================================
    # CYBERSHIELD AI - PHONE NUMBER INTELLIGENCE
    # ==========================================

    st.markdown(
        "<h2 style='color:#22D3EE;'>📱 Advanced Phone Number Checker</h2>",
        unsafe_allow_html=True
    )

    st.write(
        "Analyze international phone numbers and identify "
        "potentially suspicious caller behaviour."
    )

    st.caption(
        "This tool performs local analysis. It does not contact "
        "the phone number or verify its real-world reputation."
    )

    st.markdown("---")

    # SESSION STATE

    if "phone_scan_history" not in st.session_state:
        st.session_state.phone_scan_history = []

    if "phone_latest_report" not in st.session_state:
        st.session_state.phone_latest_report = None

    # ANALYSIS FUNCTION

    def analyze_phone_number(
        raw_number,
        region,
        behaviour_flags
    ):

        warnings = []
        details = []
        recommendations = []
        score = 0

        report = {
            "phone_number": raw_number,
            "region_input": region,
            "country": "Unknown",
            "international_format": None,
            "national_format": None,
            "number_valid": False,
            "number_possible": False,
            "number_type": "Unknown",
            "risk_score": 0,
            "risk_level": "NOT ANALYZED",
            "warnings": [],
            "details": [],
            "recommendations": [],
            "scan_time": datetime.now().astimezone().isoformat()
        }

        # BASIC INPUT VALIDATION

        if not raw_number.strip():

            report["details"].append(
                "No phone number was entered."
            )

            return report

        if not re.fullmatch(
            r"\+?[0-9\s().-]+",
            raw_number.strip()
        ):

            report["details"].append(
                "Invalid characters detected in the phone number."
            )

            return report

        # PARSE PHONE NUMBER

        try:

            parsed_number = phonenumbers.parse(
                raw_number.strip(),
                region if not raw_number.strip().startswith("+") else None
            )

        except NumberParseException:

            report["details"].append(
                "The phone number could not be parsed."
            )

            return report

        # COUNTRY AND REGION

        detected_region = region_code_for_number(parsed_number)

        country_names = {
            "IN": "India",
            "US": "United States",
            "CA": "Canada",
            "GB": "United Kingdom",
            "AU": "Australia",
            "DE": "Germany",
            "FR": "France",
            "JP": "Japan",
            "CN": "China",
            "SG": "Singapore",
            "MY": "Malaysia",
            "AE": "United Arab Emirates",
            "SA": "Saudi Arabia",
            "PK": "Pakistan",
            "BD": "Bangladesh",
            "LK": "Sri Lanka",
            "NP": "Nepal",
            "NZ": "New Zealand",
            "ZA": "South Africa",
            "NG": "Nigeria",
            "BR": "Brazil",
            "IT": "Italy",
            "ES": "Spain",
            "NL": "Netherlands",
            "SE": "Sweden",
            "CH": "Switzerland",
            "IE": "Ireland"
        }

        country = country_names.get(
            detected_region,
            detected_region or "Unknown"
        )

        report["country"] = country

        # NUMBER VALIDATION

        possible = is_possible_number(parsed_number)
        valid = is_valid_number(parsed_number)

        report["number_possible"] = possible
        report["number_valid"] = valid

        report["international_format"] = (
            phonenumbers.format_number(
                parsed_number,
                PhoneNumberFormat.INTERNATIONAL
            )
        )

        report["national_format"] = (
            phonenumbers.format_number(
                parsed_number,
                PhoneNumberFormat.NATIONAL
            )
        )

        details.append(
            f"Detected region: {country}"
        )

        details.append(
            f"Country calling code: +{parsed_number.country_code}"
        )

        if possible and valid:

            details.append(
                "Number passes the library's numbering-plan validation."
            )

        elif possible:

            score += 10

            warnings.append({
                "reason": "Number is possible but not valid under the numbering plan",
                "severity": "Low",
                "points": 10
            })

        else:

            score += 20

            warnings.append({
                "reason": "Number length or structure is not possible",
                "severity": "Medium",
                "points": 20
            })

        # NUMBER TYPE

        detected_type = number_type(parsed_number)

        number_types = {
            PhoneNumberType.MOBILE: "Mobile",
            PhoneNumberType.FIXED_LINE: "Fixed line",
            PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed line or mobile",
            PhoneNumberType.TOLL_FREE: "Toll-free",
            PhoneNumberType.PREMIUM_RATE: "Premium rate",
            PhoneNumberType.SHARED_COST: "Shared cost",
            PhoneNumberType.VOIP: "VoIP",
            PhoneNumberType.PERSONAL_NUMBER: "Personal number",
            PhoneNumberType.PAGER: "Pager",
            PhoneNumberType.UAN: "Universal access number",
            PhoneNumberType.VOICEMAIL: "Voicemail"
        }

        detected_type_name = number_types.get(
            detected_type,
            "Unknown"
        )

        report["number_type"] = detected_type_name

        details.append(
            f"Number type: {detected_type_name}"
        )

        # CALLER BEHAVIOUR ANALYSIS

        behaviour_points = {
            "otp": {
                "reason": "Caller requested an OTP or verification code",
                "points": 30,
                "severity": "High"
            },
            "pin": {
                "reason": "Caller requested a banking PIN or password",
                "points": 30,
                "severity": "High"
            },
            "payment": {
                "reason": "Caller pressured the user to transfer money",
                "points": 25,
                "severity": "High"
            },
            "impersonation": {
                "reason": "Caller claimed to represent a bank or government organization without verified identity",
                "points": 25,
                "severity": "High"
            },
            "remote": {
                "reason": "Caller asked the user to install remote-access software",
                "points": 25,
                "severity": "High"
            },
            "threat": {
                "reason": "Caller used threats or urgent pressure",
                "points": 15,
                "severity": "Medium"
            },
            "link": {
                "reason": "Caller sent an unexpected payment or login link",
                "points": 15,
                "severity": "Medium"
            }
        }

        for flag, selected in behaviour_flags.items():

            if selected and flag in behaviour_points:

                item = behaviour_points[flag]

                score += item["points"]

                warnings.append({
                    "reason": item["reason"],
                    "severity": item["severity"],
                    "points": item["points"]
                })

        # FINAL SCORE

        score = min(score, 100)

        if score >= 60:
            risk_level = "HIGH RISK"

        elif score >= 25:
            risk_level = "MEDIUM RISK"

        else:
            risk_level = "LOW RISK"

        # RECOMMENDATIONS

        if behaviour_flags.get("otp") or behaviour_flags.get("pin"):

            recommendations.append(
                "Never share OTPs, banking PINs or passwords with callers."
            )

        if behaviour_flags.get("payment"):

            recommendations.append(
                "Stop and independently verify any unexpected payment request."
            )

        if behaviour_flags.get("impersonation"):

            recommendations.append(
                "Contact the claimed organization using its official website or app."
            )

        if behaviour_flags.get("remote"):

            recommendations.append(
                "Do not install remote-access applications at an unexpected caller's request."
            )

        if behaviour_flags.get("threat"):

            recommendations.append(
                "Do not act under pressure. Verify the claim independently."
            )

        if behaviour_flags.get("link"):

            recommendations.append(
                "Do not open unexpected links or enter personal information."
            )

        if not recommendations:

            recommendations.append(
                "No suspicious caller behaviour was reported. "
                "Remain cautious with unexpected calls."
            )

        recommendations.append(
            "A valid phone number does not establish the caller's identity or trustworthiness."
        )

        report["risk_score"] = score
        report["risk_level"] = risk_level
        report["warnings"] = warnings
        report["details"] = details
        report["recommendations"] = recommendations

        return report

    # ==========================================
    # USER INPUT
    # ==========================================

    st.markdown("### 🔍 Phone Number Details")

    phone_input = st.text_input(
        "Enter phone number",
        placeholder="+91 98765 43210"
    )

    region_options = {
        "India": "IN",
        "United States": "US",
        "United Kingdom": "GB",
        "Australia": "AU",
        "Canada": "CA",
        "Germany": "DE",
        "France": "FR",
        "Singapore": "SG",
        "United Arab Emirates": "AE",
        "Pakistan": "PK",
        "Bangladesh": "BD",
        "Sri Lanka": "LK",
        "Nepal": "NP",
        "Other / Unknown": "ZZ"
    }

    selected_region = st.selectbox(
        "Default country (used when no + country code is entered)",
        list(region_options.keys())
    )

    st.markdown("---")

    st.markdown("### 🧠 Caller Behaviour Assessment")

    st.caption(
        "Select only the behaviours that actually occurred during the call."
    )

    col1, col2 = st.columns(2)

    with col1:

        otp_flag = st.checkbox(
            "Requested OTP or verification code"
        )

        pin_flag = st.checkbox(
            "Requested PIN or password"
        )

        payment_flag = st.checkbox(
            "Demanded money transfer"
        )

        impersonation_flag = st.checkbox(
            "Claimed to be a bank or government official"
        )

    with col2:

        remote_flag = st.checkbox(
            "Requested remote-access software"
        )

        threat_flag = st.checkbox(
            "Used threats or urgent pressure"
        )

        link_flag = st.checkbox(
            "Sent unexpected login or payment link"
        )

    behaviour_flags = {
        "otp": otp_flag,
        "pin": pin_flag,
        "payment": payment_flag,
        "impersonation": impersonation_flag,
        "remote": remote_flag,
        "threat": threat_flag,
        "link": link_flag
    }

    st.markdown("---")

    # ==========================================
    # ANALYZE BUTTON
    # ==========================================

    if st.button(
        "🛡️ Analyze Phone Number",
        use_container_width=True
    ):

        if not phone_input.strip():

            st.warning(
                "Please enter a phone number before analyzing."
            )

        else:

            report = analyze_phone_number(
                phone_input,
                region_options[selected_region],
                behaviour_flags
            )

            st.session_state.phone_latest_report = report

            st.session_state.phone_scan_history.append(report)

    # ==========================================
    # DISPLAY REPORT
    # ==========================================

    report = st.session_state.phone_latest_report

    if report is not None:

        st.markdown("---")

        st.markdown("### 📊 Analysis Report")

        if report["risk_level"] == "NOT ANALYZED":

            st.error(
                "The phone number could not be analyzed. "
                "Check the input and try again."
            )

        else:

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Risk Score",
                    f"{report['risk_score']}/100"
                )

            with col2:

                st.metric(
                    "Country",
                    report["country"]
                )

            with col3:

                st.metric(
                    "Number Type",
                    report["number_type"]
                )

            st.progress(
                report["risk_score"] / 100
            )

            if report["risk_level"] == "HIGH RISK":

                st.error("🚨 HIGH RISK")

            elif report["risk_level"] == "MEDIUM RISK":

                st.warning("⚠️ MEDIUM RISK")

            else:

                st.success("✅ LOW RISK")

            # VALIDATION DETAILS

            st.markdown("### 📞 Number Validation")

            st.write(
                "**Possible number:**",
                "Yes" if report["number_possible"] else "No"
            )

            st.write(
                "**Valid numbering-plan number:**",
                "Yes" if report["number_valid"] else "No"
            )

            st.write(
                "**International format:**",
                report["international_format"] or "Unavailable"
            )

            st.write(
                "**National format:**",
                report["national_format"] or "Unavailable"
            )

            # FINDINGS

            st.markdown("### 🔎 Detection Findings")

            if report["warnings"]:

                for item in report["warnings"]:

                    st.write(
                        f"**{item['severity']}** — "
                        f"{item['reason']} "
                        f"(+{item['points']} points)"
                    )

            else:

                st.success(
                    "No configured warning indicators were detected."
                )

            # TECHNICAL DETAILS

            st.markdown("### 📋 Technical Details")

            for detail in report["details"]:

                st.write("•", detail)

            # RECOMMENDATIONS

            st.markdown("### 🛡️ Safety Recommendations")

            for recommendation in report["recommendations"]:

                st.write("•", recommendation)

            # DOWNLOAD REPORT

            st.markdown("---")

            st.markdown("### 📥 Download Report")

            report_json = json.dumps(
                report,
                indent=4,
                ensure_ascii=False
            )

            st.download_button(
                "⬇️ Download Phone Analysis JSON",
                data=report_json,
                file_name="cybershield_phone_report.json",
                mime="application/json",
                use_container_width=True
            )

    # ==========================================
    # SCAN HISTORY
    # ==========================================

    st.markdown("---")

    st.markdown("### 📚 Phone Scan History")

    history = st.session_state.phone_scan_history

    st.metric(
        "Total Phone Scans",
        len(history)
    )

    if history:

        for item in reversed(history):

            with st.expander(
                f"{item['phone_number']} | "
                f"{item['risk_level']} | "
                f"{item['risk_score']}/100"
            ):

                st.write("Country:", item["country"])

                st.write(
                    "Valid:",
                    item["number_valid"]
                )

                st.write(
                    "Warnings:",
                    len(item["warnings"])
                )

                st.write(
                    "Scan time:",
                    item["scan_time"]
                )

        history_json = json.dumps(
            history,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            "⬇️ Download Complete Scan History",
            data=history_json,
            file_name="cybershield_phone_history.json",
            mime="application/json"
        )

        if st.button(
            "🗑️ Clear Phone Scan History"
        ):

            st.session_state.phone_scan_history = []
            st.session_state.phone_latest_report = None

            st.rerun()

    else:

        st.info("No phone scans have been performed yet.")

    # ==========================================
    # DISCLAIMER
    # ==========================================

    st.markdown("---")

    st.info(
        "CyberShield AI performs numbering-plan validation and "
        "rule-based caller behaviour analysis. It does not verify "
        "phone ownership, live activity, caller ID authenticity, "
        "fraud databases or actual scam reports. Risk scores are "
        "prototype indicators, not proof of fraud. Scan history "
        "is stored only in the current Streamlit session."
    )


elif page == "UPI ID Checker":

    st.title("💳 CyberShield AI - Advanced UPI ID Checker")
    st.caption("AI-assisted UPI format analysis, suspicious-pattern detection and fraud-awareness assessment.")

    st.info(
        "Security notice: A syntactically valid UPI ID does not prove that "
        "an account is genuine or trustworthy. This tool cannot identify "
        "the account owner or independently confirm fraud."
    )

    # ---------------- UPI DETECTION ENGINE ----------------

    # Risk indicators and their weights
    risk_indicators = {
        "Asked for OTP": 30,
        "Asked for UPI PIN or password": 35,
        "Asked to enter PIN to receive money": 35,
        "Demanded an urgent money transfer": 25,
        "Pretended to be a bank or government official": 25,
        "Threatened or pressured the user": 25,
        "Asked to install a remote-access application": 30,
        "Sent a suspicious payment link": 25,
        "Asked to scan a QR code to receive money": 25,
        "Asked to approve an unknown collect request": 30
    }

    # Common scam-related phrases
    suspicious_phrases = {
        "Asked for OTP": [
            "share your otp",
            "tell me your otp",
            "send otp",
            "otp verification"
        ],
        "Asked for UPI PIN or password": [
            "share your upi pin",
            "tell me your pin",
            "share your password",
            "enter your pin"
        ],
        "Asked to enter PIN to receive money": [
            "enter pin to receive",
            "pin to get refund",
            "enter upi pin to receive money"
        ],
        "Demanded an urgent money transfer": [
            "transfer money immediately",
            "send money urgently",
            "pay immediately",
            "transfer now or else"
        ],
        "Pretended to be a bank or government official": [
            "i am from your bank",
            "bank verification officer",
            "government officer calling",
            "your account will be blocked"
        ],
        "Threatened or pressured the user": [
            "police case against you",
            "arrest warrant",
            "account blocked immediately",
            "legal action immediately"
        ],
        "Asked to install a remote-access application": [
            "install anydesk",
            "install remote access",
            "share your screen",
            "install remote support app"
        ],
        "Sent a suspicious payment link": [
            "click this payment link",
            "open this unknown payment link",
            "enter your bank details here"
        ],
        "Asked to scan a QR code to receive money": [
            "scan qr to receive money",
            "scan qr to get refund",
            "scan this qr to receive payment"
        ],
        "Asked to approve an unknown collect request": [
            "approve collect request",
            "approve payment request",
            "accept this collect request"
        ]
    }

    # ---------------- INPUT SECTION ----------------

    st.subheader("🔍 UPI Account Analysis")

    with st.form("cybershield_upi_form"):

        upi_input = st.text_input(
            "Enter UPI ID",
            placeholder="example@upi",
            help="Enter the UPI ID you want to examine."
        )

        st.markdown("### Caller / Payment Behaviour")

        st.caption(
            "Select the actions reported during the interaction. "
            "Do not select anything that did not happen."
        )

        selected_behaviours = st.multiselect(
            "Suspicious activities",
            options=list(risk_indicators.keys())
        )

        conversation = st.text_area(
            "Optional: Describe the message or caller behaviour",
            placeholder="Example: The caller asked me to share my OTP...",
            height=120
        )

        analyze_button = st.form_submit_button(
            "🛡️ ANALYZE UPI ID",
            use_container_width=True
        )

    # ---------------- ANALYSIS ----------------

    if analyze_button:

        if not upi_input.strip():

            st.warning("Please enter a UPI ID before starting analysis.")

        else:

            upi_id = upi_input.strip()

            # Basic UPI format validation
            upi_pattern = (
                r"[A-Za-z0-9][A-Za-z0-9._-]{1,254}"
                r"@[A-Za-z0-9][A-Za-z0-9.-]{1,62}"
            )

            format_valid = bool(
                re.fullmatch(upi_pattern, upi_id)
            )

            # Separate username and handle
            if "@" in upi_id:
                username, handle = upi_id.rsplit("@", 1)
            else:
                username, handle = upi_id, ""

            # ---------------- RISK SCORING ----------------

            risk_score = 0
            findings = []

            # Behaviour-based scoring
            detected_behaviours = set(selected_behaviours)

            # Text-based detection
            message_lower = conversation.lower()

            for behaviour, phrases in suspicious_phrases.items():

                if any(phrase in message_lower for phrase in phrases):
                    detected_behaviours.add(behaviour)

            for behaviour in detected_behaviours:

                points = risk_indicators[behaviour]

                risk_score += points

                findings.append({
                    "Finding": behaviour,
                    "Points": points,
                    "Evidence": "User-reported behaviour"
                })

            # Username pattern analysis
            pattern_warning = False

            if format_valid:

                # Detect excessively repeated characters
                if re.search(r"(.)\1{5,}", username):
                    pattern_warning = True

                    findings.append({
                        "Finding": "Repeated-character username pattern",
                        "Points": 5,
                        "Evidence": "UPI ID structure"
                    })

                    risk_score += 5

                # Detect very long numerical username
                if re.fullmatch(r"\d{12,}", username):

                    findings.append({
                        "Finding": "Unusually long numeric username",
                        "Points": 3,
                        "Evidence": "UPI ID structure"
                    })

                    risk_score += 3

            risk_score = min(risk_score, 100)

            # ---------------- RISK CATEGORY ----------------

            if risk_score >= 60:
                risk_category = "HIGH"
                risk_color = "red"

            elif risk_score >= 25:
                risk_category = "MEDIUM"
                risk_color = "orange"

            else:
                risk_category = "LOW"
                risk_color = "green"

            # ---------------- RESULT REPORT ----------------

            report = {
                "Project": "CyberShield AI",
                "Module": "UPI ID Checker",
                "Timestamp": __import__("datetime").datetime.now().isoformat(),
                "UPI_ID": upi_id,
                "Format_Status": (
                    "Plausible format"
                    if format_valid
                    else "Invalid or unsupported format"
                ),
                "Username": username,
                "Handle": handle,
                "Risk_Score": risk_score,
                "Risk_Category": risk_category,
                "Detected_Behaviours": list(detected_behaviours),
                "Findings": findings,
                "Limitations": [
                    "Format validation does not verify account existence.",
                    "The account holder's identity is not established.",
                    "Risk scoring is based on reported behaviour and patterns.",
                    "No independent bank or NPCI fraud database verification is performed."
                ]
            }

            st.session_state["cybershield_upi_latest"] = report

            # Save detection history
            if "cybershield_upi_history" not in st.session_state:
                st.session_state["cybershield_upi_history"] = []

            st.session_state["cybershield_upi_history"].append(report)

    # ---------------- DISPLAY RESULTS ----------------

    if "cybershield_upi_latest" in st.session_state:

        result = st.session_state["cybershield_upi_latest"]

        st.divider()
        st.subheader("📊 UPI Analysis Results")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Risk Score",
                str(result["Risk_Score"]) + " / 100"
            )

        with col2:
            st.metric(
                "Risk Category",
                result["Risk_Category"]
            )

        # Format status
        if result["Format_Status"] == "Plausible format":

            st.success(
                "UPI ID format appears structurally plausible."
            )

        else:

            st.error(
                "UPI ID format is invalid or unsupported."
            )

        # Risk display
        if result["Risk_Category"] == "HIGH":

            st.error(
                "HIGH RISK: Multiple serious warning indicators "
                "were reported. Avoid proceeding with the transaction."
            )

        elif result["Risk_Category"] == "MEDIUM":

            st.warning(
                "MEDIUM RISK: Suspicious indicators were found. "
                "Verify independently before proceeding."
            )

        else:

            st.success(
                "LOW RISK SCORE: No strong warning indicators "
                "were detected in the information provided. "
                "This does NOT establish that the account is safe."
            )

        # Risk score progress
        st.progress(result["Risk_Score"] / 100)

        st.markdown("### 🔎 Detailed Findings")

        if result["Findings"]:

            st.dataframe(
                result["Findings"],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No suspicious patterns or reported behaviours "
                "were identified from the supplied information."
            )

        # UPI information
        with st.expander("UPI ID Technical Information"):

            st.write(
                "**UPI ID:**",
                result["UPI_ID"]
            )

            st.write(
                "**Username portion:**",
                result["Username"]
            )

            st.write(
                "**UPI handle:**",
                result["Handle"] if result["Handle"] else "Not detected"
            )

            st.write(
                "**Format status:**",
                result["Format_Status"]
            )

            st.caption(
                "The handle is extracted from the ID. Its provider, "
                "registration and account status have not been verified."
            )

        # Safety recommendations
        st.markdown("### 🛡️ Safety Recommendations")

        safety_tips = [
            "Never share your UPI PIN, OTP or banking password.",
            "You do not need to enter your UPI PIN to receive money.",
            "Never approve an unknown payment or collect request.",
            "Do not install remote-access applications at a caller's request.",
            "Verify payment requests independently with the organisation.",
            "Check your bank statement rather than trusting payment screenshots.",
            "Report suspected financial fraud through official channels."
        ]

        for tip in safety_tips:
            st.markdown("✓ " + tip)

        # JSON report download
        st.markdown("### 📥 Download Analysis Report")

        json_report = json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            label="⬇️ Download UPI JSON Report",
            data=json_report,
            file_name="CyberShield_UPI_Report.json",
            mime="application/json",
            use_container_width=True
        )

    # ---------------- DETECTION HISTORY ----------------

    st.divider()

    st.subheader("📜 UPI Detection History")

    upi_history = st.session_state.get(
        "cybershield_upi_history",
        []
    )

    if upi_history:

        history_display = []

        for item in reversed(upi_history):

            history_display.append({
                "UPI ID": item["UPI_ID"],
                "Risk Score": item["Risk_Score"],
                "Risk": item["Risk_Category"],
                "Format": item["Format_Status"],
                "Time": item["Timestamp"]
            })

        st.dataframe(
            history_display,
            use_container_width=True,
            hide_index=True
        )

        if st.button("🗑️ Clear UPI History"):

            st.session_state["cybershield_upi_history"] = []
            st.session_state.pop("cybershield_upi_latest", None)

            st.rerun()

    else:

        st.info("No UPI analysis history available yet.")

    # ---------------- DISCLAIMER ----------------

    st.caption(
        "CyberShield AI is an educational fraud-awareness tool. "
        "Its risk score is a heuristic assessment, not a verified "
        "fraud determination. It does not connect to NPCI, banks "
        "or live UPI account databases."
    )

   

# ---------------- CYBER AWARENESS ----------------

elif page == "Cyber Awareness":

    st.subheader("🛡️ Cyber Safety Awareness")

    tips = [
        (
            "Protect your OTP",
            "Never share an OTP with anyone, even someone claiming to be from a bank."
        ),
        (
            "Check payment requests",
            "Verify the receiver before approving a UPI payment or collect request."
        ),
        (
            "Avoid unknown links",
            "Do not open suspicious links received through SMS or messaging apps."
        ),
        (
            "Verify the sender",
            "Contact the organisation using its official website or phone number."
        ),
        (
            "Never share banking details",
            "Keep your PIN, password and CVV private."
        ),
        (
            "Avoid fake customer care numbers",
            "Use contact details published on the organisation's official website."
        ),
        (
            "Be careful with online rewards",
            "Do not pay fees or share personal information to claim unexpected prizes."
        ),
        (
            "Report cyber fraud",
            "In India, report financial cyber fraud promptly through the official 1930 helpline or cybercrime.gov.in."
        )
    ]

    for number, (title, description) in enumerate(tips, 1):

        with st.expander(f"{number}. {title}"):

            st.write(description)

    st.divider()

    st.subheader("Remember")

    st.success(
        "STOP • THINK • VERIFY • PROTECT"
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "🛡️ CyberShield AI | Educational College Prototype | "
    "Automated rule-based checks, not guaranteed fraud detection."
)

st.caption(
    "Last opened: " + datetime.now().strftime("%d-%m-%Y")
)