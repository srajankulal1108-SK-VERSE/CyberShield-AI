import streamlit as st
import cv2
import numpy as np
import re
import plotly.graph_objects as go
import json
from email import policy
from email.parser import BytesParser
from html import unescape
from urllib.parse import urlparse, parse_qs, unquote
from datetime import datetime
import phonenumbers
import urllib.request
import urllib.error
# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)



# ==========================================================
# CYBERSHIELD AI — ADVANCED PREMIUM GLOBAL DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>

/* ==========================================
   1. PREMIUM FONT IMPORT
========================================== */

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800;900&family=Archivo+Black&display=swap');


/* ==========================================
   2. ROOT COLOUR THEME
========================================== */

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




/* ==========================================
   4. MAIN APPLICATION BACKGROUND
========================================== */

.stApp {
    background:
        radial-gradient(
            ellipse at 10% 5%,
            rgba(0,217,255,0.10),
            transparent 35%
        ),
        radial-gradient(
            ellipse at 90% 15%,
            rgba(168,85,247,0.10),
            transparent 35%
        ),
        linear-gradient(
            135deg,
            #070B16,
            #0B1426,
            #080E1C
        ) !important;

    color: var(--text) !important;
    font-family: 'Montserrat', sans-serif !important;
}


/* ==========================================
   5. PAGE LAYOUT
========================================== */

.block-container {
    max-width: 1450px !important;
    padding-top: 1.5rem !important;
    padding-bottom: 3rem !important;
}


/* ==========================================
   6. GLOBAL TYPOGRAPHY
========================================== */

html,
body,
.stApp,
.stApp p,
.stApp li,
.stApp label,
.stApp input,
.stApp textarea,
.stApp button,
.stApp [data-testid="stMarkdownContainer"] {
    font-family: 'Montserrat', sans-serif !important;
}

h1 {
    font-family: 'Archivo Black', sans-serif !important;
    color: #FFFFFF !important;
    font-weight: 400 !important;
    letter-spacing: 0.3px !important;
}

h2, h3, h4, h5, h6 {
    font-family: 'Montserrat', sans-serif !important;
    color: var(--cyan) !important;
    font-weight: 900 !important;
    letter-spacing: -0.4px !important;
}

p, li, label {
    color: #D5E2F5;
    font-weight: 500;
}

small,
.stCaption {
    color: var(--muted) !important;
}

strong, b {
    font-weight: 800 !important;
}


/* ==========================================
   7. ANIMATIONS
========================================== */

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
    0% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }

    100% {
        background-position: 0% 50%;
    }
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


/* ==========================================
   8. SIDEBAR
========================================== */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #0B1426,
        #080F1D
    ) !important;

    border-right: 1px solid rgba(0,217,255,0.22);
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}



section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: var(--cyan) !important;
    font-weight: 900 !important;
}

section[data-testid="stSidebar"] p {
    color: #D5E2F5 !important;
    font-weight: 600 !important;
}

section[data-testid="stSidebar"] button {
    border-radius: 10px;
    font-weight: 700 !important;
    transition: all 0.25s ease;
}

section[data-testid="stSidebar"] button:hover {
    background: rgba(0,217,255,0.12);
    transform: translateX(4px);
}


/* ==========================================
   9. BUTTONS
========================================== */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(
        110deg,
        #087DAF,
        #2563EB,
        #7544CF
    ) !important;

    background-size: 200% 200%;

    color: #FFFFFF !important;
    border: 1px solid rgba(0,217,255,0.35) !important;
    border-radius: 11px !important;

    font-family: 'Montserrat', sans-serif !important;
    font-weight: 800 !important;

    min-height: 43px;
    transition: all 0.3s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-position: 100% 50%;
    border-color: var(--cyan) !important;
    box-shadow: 0 0 18px rgba(0,217,255,0.30);
    transform: translateY(-3px);
}

.stButton > button:active {
    transform: scale(0.97);
}


/* ==========================================
   10. INPUT FIELDS
========================================== */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #111D31 !important;
    color: #FFFFFF !important;

    border: 1px solid rgba(0,217,255,0.23) !important;
    border-radius: 10px !important;

    font-family: 'Montserrat', sans-serif !important;
    font-weight: 500 !important;

    transition: all 0.25s ease;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 13px rgba(0,217,255,0.20) !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stMultiSelect label {
    color: #D5E2F5 !important;
    font-weight: 700 !important;
}


/* ==========================================
   11. SELECT BOXES
========================================== */

div[data-baseweb="select"] > div {
    background: #111D31 !important;
    border-color: rgba(0,217,255,0.25) !important;
    border-radius: 10px !important;
}


/* ==========================================
   12. METRIC CARDS
========================================== */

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
    font-weight: 700 !important;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-weight: 900 !important;
}


/* ==========================================
   13. CUSTOM FEATURE CARDS
========================================== */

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
    font-family: 'Archivo Black', sans-serif !important;
    font-size: 34px;
    margin: 0 0 10px 0;
}

.metric-card h3 {
    color: var(--cyan) !important;
    font-size: 18px;
    margin: 0 0 9px 0;
    font-weight: 900 !important;
}

.metric-card p {
    color: #B8C8DC;
    font-size: 14px;
    line-height: 1.6;
}


/* ==========================================
   14. RESULT CARDS
========================================== */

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


/* ==========================================
   15. ALERTS
========================================== */

div[data-testid="stAlert"] {
    border-radius: 12px;
    animation: pageReveal 0.5s ease both;
}


/* ==========================================
   16. EXPANDERS
========================================== */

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


/* ==========================================
   17. TABS
========================================== */

button[data-baseweb="tab"] {
    color: #AFC1D8;
    font-family: 'Montserrat', sans-serif !important;
    font-weight: 800 !important;
    transition: all 0.25s ease;
}

button[data-baseweb="tab"]:hover {
    color: var(--cyan) !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--cyan) !important;
    border-bottom-color: var(--cyan) !important;
}


/* ==========================================
   18. PROGRESS BAR
========================================== */

.stProgress > div > div > div {
    background: linear-gradient(
        90deg,
        #00D9FF,
        #367BFF,
        #A855F7
    );

    transition: width 0.5s ease;
}


/* ==========================================
   19. FILE UPLOADER
========================================== */

div[data-testid="stFileUploader"] {
    background: #111D31;
    border: 1px dashed rgba(0,217,255,0.4);
    border-radius: 12px;
    padding: 10px;
}


/* ==========================================
   20. DATA TABLES
========================================== */

div[data-testid="stDataFrame"] {
    border: 1px solid rgba(0,217,255,0.20);
    border-radius: 12px;
    overflow: hidden;
}


/* ==========================================
   21. DIVIDERS
========================================== */

hr {
    border-color: rgba(0,217,255,0.17);
}


/* ==========================================
   22. SCROLLBAR
========================================== */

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

::-webkit-scrollbar-thumb:hover {
    background: #00D9FF;
}


/* ==========================================
   23. RESPONSIVE MOBILE DESIGN
========================================== */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 0.8rem 2rem 0.8rem !important;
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


/* ==========================================
   24. ACCESSIBILITY
========================================== */

@media (prefers-reduced-motion: reduce) {

    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
    }
}

/* FIX STREAMLIT SIDEBAR ICON FONT */

.material-symbols-rounded,
span.material-symbols-rounded,
section[data-testid="stSidebar"] .material-symbols-rounded {
    font-family: "Material Symbols Rounded" !important;
    font-weight: normal !important;
    font-style: normal !important;
    font-size: 24px !important;
    line-height: 1 !important;
    letter-spacing: normal !important;
    text-transform: none !important;
    white-space: nowrap !important;
    word-wrap: normal !important;
    direction: ltr !important;
    font-feature-settings: "liga" !important;
    -webkit-font-feature-settings: "liga" !important;
    -webkit-font-smoothing: antialiased !important;
}

/* REMOVE HEADER BAR BACKGROUND */
header[data-testid="stHeader"] {
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
}

/* KEEP SIDEBAR EXPAND BUTTON VISIBLE */
button[data-testid="stSidebarCollapsedControl"] {
    visibility: visible !important;
    opacity: 1 !important;
    background: transparent !important;
    color: #00D9FF !important;
}

/* REMOVE TOP DECORATION LINE */
div[data-testid="stDecoration"] {
    display: none !important;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# END OF CYBERSHIELD AI GLOBAL DESIGN SYSTEM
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


# ---------------- MESSAGE ANALYSIS ----------------

MESSAGE_PATTERNS = {
    "OTP, PIN or password theft": [
        r"\botp\b", r"\bone time password\b", r"\bshare.{0,20}(?:otp|pin|password)\b",
        r"\b(?:enter|send|provide|confirm).{0,20}(?:otp|pin|password)\b",
        r"\b(?:cvv|card number|expiry date)\b"
    ],

    "Bank account impersonation": [
        r"\b(?:bank|banking).{0,30}(?:blocked|suspended|closed|frozen|expired)\b",
        r"\b(?:kyc|re-kyc).{0,30}(?:update|verify|complete|expire)\b",
        r"\baccount.{0,25}(?:block|suspend|freeze|close)\b",
        r"\b(?:sbi|hdfc|icici|axis|canara|kotak).{0,30}(?:verify|update|blocked)\b"
    ],

    "UPI and payment fraud": [
        r"\bupi\b", r"\bcollect request\b", r"\bscan.{0,20}qr\b",
        r"\breceive.{0,20}money\b", r"\bpay.{0,20}(?:fee|charge|tax)\b",
        r"\b(?:send|transfer|deposit).{0,25}(?:money|amount|payment)\b",
        r"\b(?:upi pin|payment pin)\b"
    ],

    "Phishing and fake login": [
        r"\bclick.{0,20}(?:link|here|below)\b",
        r"\bverify.{0,20}(?:account|identity|details)\b",
        r"\blogin.{0,20}(?:here|below|immediately)\b",
        r"\baccount verification\b", r"\bupdate your details\b"
    ],

    "Identity and personal data theft": [
        r"\b(?:aadhaar|pan card|passport).{0,30}(?:send|upload|verify|share)\b",
        r"\b(?:identity|personal details).{0,25}(?:verify|submit|share)\b",
        r"\bdate of birth\b", r"\bidentity proof\b"
    ],

    "Remote access and screen-sharing scams": [
        r"\b(?:install|download).{0,25}(?:anydesk|teamviewer|remote access)\b",
        r"\b(?:screen share|remote access|screen control)\b",
        r"\b(?:grant|allow).{0,20}(?:access|control)\b"
    ],

    "Fake government or police messages": [
        r"\b(?:police|cbi|customs|court|government).{0,35}(?:notice|case|arrest|fine|verify)\b",
        r"\b(?:digital arrest|legal notice|arrest warrant)\b",
        r"\bgovernment.{0,25}(?:scheme|subsidy|benefit)\b"
    ],

    "Fake customer care": [
        r"\b(?:customer care|customer support|helpline).{0,30}(?:call|contact|number)\b",
        r"\bcall.{0,20}(?:customer care|support team)\b",
        r"\b(?:refund|complaint).{0,25}(?:support|agent|number)\b"
    ],

    "Job and recruitment fraud": [
        r"\b(?:job|work|employment).{0,30}(?:registration fee|deposit|payment)\b",
        r"\b(?:work from home|part time job).{0,35}(?:earn|income|fee|deposit)\b",
        r"\b(?:interview|selection).{0,25}(?:fee|payment)\b",
        r"\bguaranteed job\b", r"\bjob offer.{0,20}fee\b"
    ],

    "Investment and trading fraud": [
        r"\b(?:guaranteed|fixed).{0,20}(?:profit|return)\b",
        r"\bdouble your money\b", r"\bhigh returns\b",
        r"\b(?:investment|trading|crypto).{0,30}(?:guaranteed|risk free|deposit)\b",
        r"\b(?:forex|stock tips|crypto signals)\b"
    ],

    "Lottery and prize fraud": [
        r"\b(?:you have won|you won|lucky winner)\b",
        r"\b(?:lottery|jackpot|prize money|free gift)\b",
        r"\bclaim.{0,20}(?:prize|reward|gift)\b",
        r"\bwinning amount\b"
    ],

    "Loan and credit fraud": [
        r"\binstant loan\b", r"\bloan approved\b",
        r"\b(?:loan|credit).{0,30}(?:processing fee|advance fee|deposit)\b",
        r"\bno documents required\b", r"\bguaranteed loan\b"
    ],

    "Delivery and courier scams": [
        r"\b(?:parcel|package|courier).{0,30}(?:held|blocked|failed|customs|address)\b",
        r"\bdelivery.{0,25}(?:fee|payment|confirm|failed)\b",
        r"\btrack your parcel\b"
    ],

    "Shopping and refund fraud": [
        r"\brefund.{0,25}(?:pending|failed|claim|process)\b",
        r"\border.{0,25}(?:cancelled|blocked|refund)\b",
        r"\b(?:cashback|discount).{0,25}(?:claim|link|verify)\b"
    ],

    "Subscription and account renewal scams": [
        r"\bsubscription.{0,25}(?:expired|renew|payment|cancel)\b",
        r"\bauto.?debit\b", r"\baccount.{0,20}renewal\b",
        r"\bservice.{0,20}(?:suspended|disconnected)\b"
    ],

    "Advance fee requests": [
        r"\bprocessing fee\b", r"\bregistration fee\b",
        r"\bsecurity deposit\b", r"\badvance payment\b",
        r"\bpay.{0,20}(?:tax|fee|charge).{0,20}to claim\b"
    ],

    "Charity and donation impersonation": [
        r"\b(?:donate|donation).{0,30}(?:urgent|transfer|upi|payment)\b",
        r"\bcharity.{0,25}(?:fund|donate|payment)\b",
        r"\bemergency relief fund\b"
    ],

    "Emergency money requests": [
        r"\b(?:friend|family|relative).{0,30}(?:accident|hospital|emergency)\b",
        r"\bsend money urgently\b",
        r"\bneed money immediately\b"
    ],

    "Threats and intimidation": [
        r"\b(?:account|card|sim).{0,25}(?:blocked|suspended|terminated)\b",
        r"\b(?:legal action|arrest|penalty|fine).{0,30}(?:pay|immediately|today)\b",
        r"\blast warning\b", r"\bfinal notice\b"
    ],

    "Suspicious links": [
        r"https?://\S+",
        r"\bbit\.ly/\S*", r"\btinyurl\.com/\S*",
        r"\bcutt\.ly/\S*", r"\bt\.co/\S*",
        r"\bclick here\b", r"\bopen this link\b"
    ],

    "Urgency and psychological pressure": [
        r"\bimmediately\b", r"\bwithin \d+ hours?\b",
        r"\bact now\b", r"\burgent\b",
        r"\bexpires today\b", r"\bdo not delay\b",
        r"\blimited time\b"
    ],

    "Secrecy and manipulation": [
        r"\bdo not tell anyone\b", r"\bkeep this secret\b",
        r"\bdo not inform your bank\b",
        r"\bdo not contact customer care\b",
        r"\bdo not share this message\b"
    ],

    "Suspicious contact and impersonation": [
        r"\bnew number\b", r"\bchanged my number\b",
        r"\bpretending to be\b", r"\bofficial representative\b",
        r"\bverify this sender\b"
    ]
}


def analyze_message(message):

    if not message or not message.strip():
        return []

    text = re.sub(r"\s+", " ", message.lower()).strip()

    warning_signs = []

    for category, patterns in MESSAGE_PATTERNS.items():

        found = []

        for pattern in patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE)

            for match in matches:
                phrase = match.group(0).strip()

                if phrase and phrase not in found:
                    found.append(phrase)

        if found:
            warning_signs.append((category, found))

    return warning_signs


def get_message_level(warnings):

    if not warnings:
        return "NO OBVIOUS WARNING SIGNS", "🟢"

    categories = {category for category, found in warnings}

    high_risk_categories = {
        "OTP, PIN or password theft",
        "UPI and payment fraud",
        "Identity and personal data theft",
        "Remote access and screen-sharing scams",
        "Phishing and fake login",
        "Bank account impersonation",
        "Fake government or police messages"
    }

    high_risk_found = categories.intersection(high_risk_categories)

    if len(high_risk_found) >= 1 and len(categories) >= 2:
        return "HIGH RISK", "🔴"

    if len(categories) >= 3:
        return "HIGH RISK", "🔴"

    return "SUSPICIOUS", "🟡"


# ---------------- URL ANALYSIS ----------------

# ---------------- URL ANALYSIS ----------------


def check_google_safe_browsing(url):
    try:
        api_key = st.secrets["google"]["safe_browsing_api_key"]

        if not api_key or not api_key.strip():
            return None, "Google API key is missing."

        api_url = (
            "https://safebrowsing.googleapis.com/v4/"
            "threatMatches:find?key=" + api_key.strip()
        )

        payload = {
            "client": {
                "clientId": "CyberShieldAI",
                "clientVersion": "1.0"
            },
            "threatInfo": {
                "threatTypes": [
                    "MALWARE",
                    "SOCIAL_ENGINEERING",
                    "UNWANTED_SOFTWARE",
                    "POTENTIALLY_HARMFUL_APPLICATION"
                ],
                "platformTypes": ["ANY_PLATFORM"],
                "threatEntryTypes": ["URL"],
                "threatEntries": [{"url": url}]
            }
        }

        data = json.dumps(payload).encode("utf-8")

        request = urllib.request.Request(
            api_url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(request, timeout=15) as response:
            result = json.loads(response.read().decode("utf-8"))

        return bool(result.get("matches")), None

    except urllib.error.HTTPError as error:
        details = error.read().decode("utf-8", errors="replace")
        try:
            details = json.loads(details).get("error", {}).get(
                "message", details
            )
        except Exception:
            pass

        return None, f"Google API HTTP {error.code}: {details}"

    except KeyError:
        return None, "Google API key is missing from Streamlit secrets."

    except Exception as error:
        return None, f"{type(error).__name__}: {str(error)}"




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

        # Google Safe Browsing API check
        is_unsafe, api_error = check_google_safe_browsing(cleaned_url)
        if api_error:
            st.warning(f"Google safe Browsing API error:{api_error}")

        if is_unsafe is True:
            warnings.append(
                "Google Safe Browsing identified this URL as potentially unsafe."
            )

        elif is_unsafe is None:
            warnings.append(
                "Google Safe Browsing check could not be completed. "
                "The URL has not been verified by Google."
            )

        # Existing local security checks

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
    border: 1px solid rgba(34, 211, 238, 0.25);
    border-radius: 16px;
    padding: 20px;
    height: 145px;
    min-height: 145px;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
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
    border: 1px solid rgba(34, 211, 238, 0.20);
    border-radius: 16px;
    padding: 20px;
    height: 205px;
    min-height: 205px;
    box-sizing: border-box;
    display: flex;
    flex-direction: column;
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

    st.subheader("🔗 CyberShield AI - Website Security Scanner")

    st.write(
        "Check suspicious URLs using Google Safe Browsing "
        "and additional security indicators."
    )

    if "url_history" not in st.session_state:
        st.session_state.url_history = []

  

    # ---------------- URL INPUT ----------------

    url = st.text_input(
        "Enter Website URL",
        placeholder="https://example.com",
        key="link_checker_url"
    )

    # ---------------- SCAN BUTTON ----------------

    if st.button("🔍 Analyse Website", use_container_width=True):

        warnings, error = analyze_url(url)

        if error:

            st.error(error)

        else:

            # ---------------- URL INFORMATION ----------------

            cleaned_url = url.strip()

            if not cleaned_url.lower().startswith(
                ("http://", "https://")
            ):
                cleaned_url = "https://" + cleaned_url

            parsed_url = urlparse(cleaned_url)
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

            # ---------------- GOOGLE API STATUS ----------------

            google_unsafe = any(
                "Google Safe Browsing identified" in warning
                for warning in warnings
            )

            google_check_failed = any(
                "Google Safe Browsing check could not be completed"
                in warning
                for warning in warnings
            )

            # ---------------- RISK SCORE ----------------

            if google_unsafe:

                risk_score = 100
                risk_level = "EXTREME RISK"

            else:

                risk_score = min(len(warnings) * 15, 75)

                if is_shortened:
                    risk_score = min(risk_score + 20, 100)

                if google_check_failed:
                    risk_level = "UNVERIFIED"

                elif risk_score >= 70:
                    risk_level = "HIGH RISK"

                elif risk_score >= 30:
                    risk_level = "MEDIUM RISK"

                else:
                    risk_level = "LOW RISK"

            # ---------------- RESULTS ----------------

            st.divider()

            st.subheader("📊 Website Analysis Results")

            st.metric(
                "Website Risk Score",
                f"{risk_score}/100"
            )

            st.progress(risk_score / 100)

            if google_unsafe:

                st.error("🚨 EXTREME ALERT")

                st.write(
                    "Google Safe Browsing identified this URL "
                    "as potentially dangerous."
                )

            elif google_check_failed:

                st.warning("⚠️ VERIFICATION FAILED")

                st.write(
                    "Google Safe Browsing could not verify this URL. "
                    "Do not treat this result as safe."
                )

            elif risk_level == "HIGH RISK":

                st.error("🔴 HIGH RISK")

                st.write(
                    "Multiple suspicious website indicators detected."
                )

            elif risk_level == "MEDIUM RISK":

                st.warning("🟠 MEDIUM RISK")

                st.write(
                    "Some suspicious website indicators were detected."
                )

            else:

                st.success("🟢 No threat detected")

                st.write(
                    "Google Safe Browsing reported no matching threat. "
                    "Basic URL analysis was also performed."
                )

            # ---------------- GOOGLE SAFE BROWSING ----------------

            st.markdown("### 🌐 Google Safe Browsing API Status")

            if google_unsafe:

                st.error("🚨 Unsafe URL match reported by Google.")

            elif google_check_failed:

                st.warning(
                    "Verification failed. Google did not complete "
                    "the security check."
                )

            else:

                st.success(
                    "✅ No threat detected by Google Safe Browsing."
                )

            # ---------------- SECURITY INDICATORS ----------------

            st.markdown("### 🔍 Security Indicators")

            if is_shortened:

                st.warning("⚠️ Shortened URL detected.")

            if re.match(
                r"^\d{1,3}(\.\d{1,3}){3}$",
                hostname
            ):

                st.warning(
                    "⚠️ Website uses an IP address instead of a domain."
                )

            if parsed_url.scheme.lower() == "https":

                st.success("🔒 HTTPS connection detected.")

            else:

                st.warning("⚠️ HTTPS is not used.")

            if "@" in cleaned_url:

                st.warning("⚠️ URL contains an @ symbol.")

            # ---------------- WARNING SIGNS ----------------

            if warnings:

                st.markdown("### ⚠️ Detected Warning Signs")

                for warning in warnings:

                    st.write("• " + warning)

            else:

                st.info(
                    "No additional basic URL warning patterns detected."
                )

            # ---------------- RECOMMENDATIONS ----------------

            st.markdown("### 🛡️ Safety Recommendations")

            st.write("""
            - Verify the official website domain.
            - Avoid unknown shortened links.
            - Never share OTPs or passwords.
            - Check website spelling carefully.
            - HTTPS does not guarantee website safety.
            - Do not visit URLs reported as dangerous.
            """)

            # ---------------- SAVE HISTORY ----------------

            st.session_state.url_history.append({

                "Website": cleaned_url[:80],
                "Risk Score": risk_score,
                "Risk Level": risk_level,
                "Google API": (
                    "Threat detected"
                    if google_unsafe
                    else "Verification failed"
                    if google_check_failed
                    else "No threat detected"
                ),
                "Warnings": len(warnings)

            })

            st.session_state.url_history = (
                st.session_state.url_history[-10:]
            )

    # ---------------- DETECTION HISTORY ----------------

    st.divider()

    st.subheader("📜 Website Detection History")

    if st.session_state.url_history:

        st.dataframe(
            st.session_state.url_history,
            use_container_width=True
        )

    else:

        st.info("No website detection history available yet.")

    # ---------------- IMPORTANT INFORMATION ----------------

    st.info("""
    CyberShield AI uses Google Safe Browsing API and basic
    URL pattern analysis.

    A clean result does not guarantee that a website is safe.
    If Google verification fails, the URL remains unverified.
    """)


 

# ---------------- QR CODE CHECKER ----------------

if page == "QR Code Checker":

    st.subheader("📷 Advanced QR Code Security Analyzer")

    st.write(
        "Identify QR types, extract payment information, "
        "inspect encoded owner details and analyse security risks."
    )

    uploaded_file = st.file_uploader(
        "Upload QR Code Image",
        type=["png", "jpg", "jpeg", "bmp", "webp"],
        key="qr_code_upload"
    )

    if uploaded_file is not None:

        # Read QR image
        image_bytes = uploaded_file.getvalue()
        image_array = np.frombuffer(image_bytes, dtype=np.uint8)
        image = cv2.imdecode(image_array, cv2.IMREAD_COLOR)

        if image is None:

            st.error("Unable to read the image.")

        else:

            detector = cv2.QRCodeDetector()
            decoded_text, points, _ = detector.detectAndDecode(image)

            if not decoded_text:

                st.warning(
                    "No readable QR code detected. "
                    "Try a clearer image."
                )

            else:

                decoded_text = decoded_text.strip()

                parsed = urlparse(decoded_text)
                scheme = parsed.scheme.lower()
                content_lower = decoded_text.lower()

                st.success("QR code decoded successfully.")

                # ---------------- QR TYPE DETECTION ----------------

                st.markdown("## 🔍 QR Identification")

                is_upi = (
                    scheme == "upi"
                    and (
                        parsed.netloc.lower() == "pay"
                        or parsed.path.strip("/").lower() == "pay"
                    )
                )

                is_url = (
                    scheme in ["http", "https"]
                    and bool(parsed.hostname)
                )

                is_wifi = content_lower.startswith("wifi:")
                is_vcard = (
                    "begin:vcard" in content_lower
                    or content_lower.startswith("mecard:")
                )
                is_email = scheme == "mailto"
                is_phone = scheme == "tel"
                is_sms = (
                    scheme == "sms"
                    or content_lower.startswith("smsto:")
                )
                is_location = scheme == "geo"

                # ---------------- UPI PAYMENT QR ----------------

                if is_upi:

                    st.success("💳 UPI PAYMENT QR DETECTED")

                    upi_data = parse_qs(parsed.query)

                    upi_id = upi_data.get("pa", [""])[0]
                    payee_name = upi_data.get("pn", [""])[0]
                    amount = upi_data.get("am", [""])[0]
                    currency = upi_data.get("cu", ["INR"])[0]
                    note = upi_data.get("tn", [""])[0]
                    merchant_code = upi_data.get("mc", [""])[0]
                    transaction_reference = upi_data.get("tr", [""])[0]

                    st.markdown("### 👤 Recipient Information")

                    st.write(
                        "**Payee / Merchant Name:**",
                        unquote(payee_name) if payee_name else "Not provided"
                    )

                    st.write(
                        "**UPI ID:**",
                        unquote(upi_id) if upi_id else "Not provided"
                    )

                    st.write(
                        "**Merchant Category Code:**",
                        merchant_code or "Not provided"
                    )

                    st.markdown("### 💰 Payment Information")

                    st.write(
                        "**Amount:**",
                        f"{amount} {currency}" if amount else "Not specified"
                    )

                    st.write(
                        "**Payment Note:**",
                        unquote(note) if note else "Not provided"
                    )

                    st.write(
                        "**Transaction Reference:**",
                        transaction_reference or "Not provided"
                    )

                    st.markdown("### 📱 Payment Compatibility")

                    st.info(
                        "This is a UPI-compatible payment QR. "
                        "It may be usable with PhonePe, Google Pay, "
                        "Paytm and other supported UPI applications. "
                        "The originating app cannot be confirmed "
                        "from a generic UPI QR."
                    )

                    # Basic UPI format validation
                    st.markdown("### 🛡️ UPI Security Analysis")

                    upi_valid = (
                        bool(upi_id)
                        and bool(re.fullmatch(
                            r"[^@\s]+@[^@\s]+",
                            unquote(upi_id)
                        ))
                    )

                    if not upi_id:

                        st.error(
                            "UPI recipient ID is missing."
                        )

                    elif not upi_valid:

                        st.warning(
                            "UPI ID has an unusual format. "
                            "Verify it independently."
                        )

                    else:

                        st.info(
                            "UPI ID format detected. "
                            "This does not verify account ownership."
                        )

                    if not payee_name:

                        st.warning(
                            "No recipient name is encoded in this QR."
                        )

                    if amount:

                        try:
                            payment_amount = float(amount)

                            if payment_amount <= 0:
                                st.warning(
                                    "The encoded payment amount "
                                    "is invalid or unusual."
                                )

                        except ValueError:

                            st.warning(
                                "The encoded payment amount "
                                "could not be interpreted."
                            )

                    st.warning(
                        "Always compare the recipient name and amount "
                        "inside your trusted payment app before paying."
                    )

                    st.error(
                        "Never enter your UPI PIN to receive money. "
                        "CyberShield AI never initiates payments."
                    )

                    st.caption(
                        "Recipient information is extracted from QR data "
                        "and is not independently verified."
                    )

                # ---------------- WEBSITE QR ----------------

                elif is_url:

                    st.success("🌐 WEBSITE QR DETECTED")

                    st.markdown("### Website Information")

                    st.write("**Domain:**", parsed.hostname)
                    st.write("**Protocol:**", scheme.upper())
                    st.code(decoded_text)

                    st.markdown("### 🔍 Website Security Analysis")

                    warnings, error = analyze_url(decoded_text)

                    if error:

                        st.error(error)

                    else:

                        google_unsafe = any(
                            "Google Safe Browsing identified" in warning
                            for warning in warnings
                        )

                        google_failed = any(
                            "Google Safe Browsing check could not be completed"
                            in warning
                            for warning in warnings
                        )

                        # Avoid counting API failure as a threat
                        local_warnings = [
                            warning for warning in warnings
                            if "Google Safe Browsing check could not be completed"
                            not in warning
                        ]

                        if google_unsafe:

                            risk_score = 100

                        else:

                            risk_score = min(
                                len(local_warnings) * 15,
                                75
                            )

                        if risk_score >= 70:

                            risk_level = "HIGH RISK"

                        elif risk_score >= 30:

                            risk_level = "MEDIUM RISK"

                        else:

                            risk_level = "LOW RISK"

                        st.metric(
                            "Website Risk Score",
                            f"{risk_score}/100"
                        )

                        st.progress(risk_score / 100)

                        if google_unsafe:

                            st.error(
                                "🔴 HIGH RISK - Google Safe Browsing "
                                "identified this URL as potentially unsafe."
                            )

                        elif risk_level == "HIGH RISK":

                            st.error("🔴 HIGH RISK")

                        elif risk_level == "MEDIUM RISK":

                            st.warning("🟠 MEDIUM RISK")

                        else:

                            st.success("🟢 LOW RISK")

                        if google_failed:

                            st.warning(
                                "Google Safe Browsing could not complete "
                                "the check. The URL is unverified."
                            )

                        if local_warnings:

                            st.markdown("### ⚠️ Warning Signs")

                            for warning in local_warnings:

                                st.write("⚠️ " + warning)

                        else:

                            st.info(
                                "No basic URL warning patterns detected. "
                                "This does not guarantee safety."
                            )

                # ---------------- WIFI QR ----------------

                elif is_wifi:

                    st.success("📶 WI-FI QR CODE DETECTED")

                    ssid_match = re.search(
                        r"(?:^|;)S:((?:\\.|[^;])*)",
                        decoded_text
                    )

                    ssid = (
                        ssid_match.group(1).replace("\\;", ";")
                        if ssid_match else "Not identified"
                    )

                    st.write("**Wi-Fi Network Name:**", ssid)

                    st.info(
                        "Wi-Fi connection information is encoded "
                        "in this QR. The password is intentionally "
                        "not displayed."
                    )

                # ---------------- CONTACT QR ----------------

                elif is_vcard:

                    st.success("👤 CONTACT QR DETECTED")

                    name_match = re.search(
                        r"(?im)^(?:FN|N):(.+)$",
                        decoded_text
                    )

                    phone_match = re.search(
                        r"(?im)^TEL[^:]*:(.+)$",
                        decoded_text
                    )

                    email_match = re.search(
                        r"(?im)^EMAIL[^:]*:(.+)$",
                        decoded_text
                    )

                    st.write(
                        "**Encoded Name:**",
                        name_match.group(1).strip()
                        if name_match else "Not provided"
                    )

                    st.write(
                        "**Phone Number:**",
                        phone_match.group(1).strip()
                        if phone_match else "Not provided"
                    )

                    st.write(
                        "**Email:**",
                        email_match.group(1).strip()
                        if email_match else "Not provided"
                    )

                    st.info(
                        "These details are extracted from the QR "
                        "and do not verify the person's identity."
                    )

                # ---------------- EMAIL QR ----------------

                elif is_email:

                    st.success("✉️ EMAIL QR DETECTED")

                    st.write(
                        "**Email Address:**",
                        unquote(parsed.path)
                    )

                    email_data = parse_qs(parsed.query)

                    st.write(
                        "**Subject:**",
                        email_data.get("subject", ["Not provided"])[0]
                    )

                    st.warning(
                        "Verify the recipient before sending sensitive "
                        "information."
                    )

                # ---------------- PHONE QR ----------------

                elif is_phone:

                    st.success("📞 PHONE NUMBER QR DETECTED")

                    st.write(
                        "**Encoded Phone Number:**",
                        unquote(parsed.path)
                    )

                    st.info(
                        "The phone number is extracted from the QR. "
                        "Its owner's identity cannot be confirmed."
                    )

                # ---------------- SMS QR ----------------

                elif is_sms:

                    st.success("💬 SMS QR DETECTED")

                    st.code(decoded_text)

                    st.warning(
                        "Review the recipient and message before "
                        "sending an SMS."
                    )

                # ---------------- LOCATION QR ----------------

                elif is_location:

                    st.success("📍 LOCATION QR DETECTED")

                    st.write(
                        "**Encoded Location:**",
                        unquote(parsed.path)
                    )

                    st.info(
                        "This QR contains location information. "
                        "Verify the location before travelling."
                    )

                # ---------------- OTHER QR ----------------

                else:

                    st.info("📝 TEXT / OTHER QR DETECTED")

                    st.markdown("### Extracted Content")

                    st.code(decoded_text)

                    st.warning(
                        "This QR format is not recognised by "
                        "the current identification rules."
                    )

    # ---------------- SAFETY INFORMATION ----------------

    st.divider()

    st.markdown("### 🛡️ QR Security Recommendations")

    st.write("""
    - Verify the recipient before making payments.
    - Check the UPI ID and displayed recipient name.
    - Never enter a UPI PIN to receive money.
    - Avoid unknown or suspicious website links.
    - Do not trust encoded names as proof of identity.
    - Do not share passwords or OTPs.
    - A clean scan does not guarantee that a QR code is safe.
    """)

    st.caption(
        "CyberShield AI | QR identification and security analysis. "
        "It does not open links or initiate payments."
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

elif page == "Phone Number Checker":

    import re
    import json
    import phonenumbers
    import streamlit as st

    from datetime import datetime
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
    # SESSION STATE
    # ==========================================

    if "phone_scan_history" not in st.session_state:
        st.session_state.phone_scan_history = []

    if "phone_latest_report" not in st.session_state:
        st.session_state.phone_latest_report = None

    # ==========================================
    # COUNTRY INFORMATION
    # ==========================================

    country_names = {
        "IN": ("India", "🇮🇳"),
        "US": ("United States", "🇺🇸"),
        "GB": ("United Kingdom", "🇬🇧"),
        "AU": ("Australia", "🇦🇺"),
        "CA": ("Canada", "🇨🇦"),
        "DE": ("Germany", "🇩🇪"),
        "FR": ("France", "🇫🇷"),
        "SG": ("Singapore", "🇸🇬"),
        "AE": ("United Arab Emirates", "🇦🇪"),
        "PK": ("Pakistan", "🇵🇰"),
        "BD": ("Bangladesh", "🇧🇩"),
        "LK": ("Sri Lanka", "🇱🇰"),
        "NP": ("Nepal", "🇳🇵"),
        "NZ": ("New Zealand", "🇳🇿"),
        "JP": ("Japan", "🇯🇵"),
        "BR": ("Brazil", "🇧🇷"),
        "ZA": ("South Africa", "🇿🇦"),
        "IT": ("Italy", "🇮🇹"),
        "ES": ("Spain", "🇪🇸"),
        "RU": ("Russia", "🇷🇺")
    }

    number_types = {
        PhoneNumberType.MOBILE: "Mobile",
        PhoneNumberType.FIXED_LINE: "Fixed Line",
        PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed Line / Mobile",
        PhoneNumberType.TOLL_FREE: "Toll Free",
        PhoneNumberType.PREMIUM_RATE: "Premium Rate",
        PhoneNumberType.SHARED_COST: "Shared Cost",
        PhoneNumberType.VOIP: "VoIP",
        PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
        PhoneNumberType.PAGER: "Pager",
        PhoneNumberType.UAN: "Universal Access Number",
        PhoneNumberType.VOICEMAIL: "Voicemail",
        PhoneNumberType.UNKNOWN: "Unknown"
    }

    # ==========================================
    # PHONE NUMBER ANALYSIS
    # ==========================================

    def analyze_phone_number(raw_number, selected_region, flags):

        report = {
            "phone_number": raw_number,
            "scan_time": datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"),
            "risk_score": 0,
            "risk_level": "Low",
            "warnings": [],
            "recommendations": [],
            "behaviour_flags": flags
        }

        # Basic input checks
        cleaned = re.sub(r"[\s().-]", "", raw_number)

        if not cleaned:
            report["error"] = "Please enter a phone number."
            return report

        if not re.fullmatch(r"\+?\d+", cleaned):
            report["error"] = "Enter a valid phone number format."
            return report

        # Automatic international detection
        region = None if cleaned.startswith("+") else selected_region

        try:
            parsed = phonenumbers.parse(cleaned, region)
        except NumberParseException:
            report["error"] = "Unable to parse this phone number."
            return report

        # Country detection
        detected_region = region_code_for_number(parsed)

        if detected_region:
            country, flag = country_names.get(
                detected_region,
                (detected_region, "🌍")
            )
        else:
            country = "Unknown"
            flag = "🌍"

        report["country"] = country
        report["country_flag"] = flag
        report["country_code"] = "+" + str(parsed.country_code)
        report["international_format"] = phonenumbers.format_number(
            parsed, PhoneNumberFormat.INTERNATIONAL
        )
        report["national_format"] = phonenumbers.format_number(
            parsed, PhoneNumberFormat.NATIONAL
        )
        report["e164_format"] = phonenumbers.format_number(
            parsed, PhoneNumberFormat.E164
        )

        # Validation
        possible = is_possible_number(parsed)
        valid = is_valid_number(parsed)

        report["possible"] = possible
        report["valid"] = valid

        if not possible:
            report["risk_score"] += 20
            report["warnings"].append(
                "The number does not match the expected numbering length."
            )

        elif not valid:
            report["risk_score"] += 15
            report["warnings"].append(
                "The number is possible but is not valid under numbering rules."
            )

        # Number type
        phone_type = number_type(parsed)

        report["number_type"] = number_types.get(
            phone_type, "Unknown"
        )

        # Carrier lookup (may be unavailable)
        carrier_name = carrier.name_for_number(parsed, "en")

        report["carrier"] = carrier_name if carrier_name else "Unavailable"

        # Behaviour analysis
        risk_rules = {
            "OTP requested unexpectedly": 30,
            "PIN or password requested": 30,
            "Payment or money transfer requested": 25,
            "Impersonation of bank or government": 25,
            "Remote access app requested": 25,
            "Threats or urgent pressure": 15,
            "Unexpected suspicious link": 15
        }

        for behaviour, points in risk_rules.items():

            if behaviour in flags:
                report["risk_score"] += points
                report["warnings"].append(behaviour)

        report["risk_score"] = min(
            report["risk_score"], 100
        )

        # Risk classification
        if report["risk_score"] >= 60:
            report["risk_level"] = "High"

        elif report["risk_score"] >= 25:
            report["risk_level"] = "Medium"

        else:
            report["risk_level"] = "Low"

        # Recommendations
        if "OTP requested unexpectedly" in flags:
            report["recommendations"].append(
                "Never share an OTP with an unexpected caller."
            )

        if "PIN or password requested" in flags:
            report["recommendations"].append(
                "Never disclose your PIN or password."
            )

        if "Payment or money transfer requested" in flags:
            report["recommendations"].append(
                "Verify payment requests using an official channel."
            )

        if "Impersonation of bank or government" in flags:
            report["recommendations"].append(
                "Contact the organisation using its official website or app."
            )

        if "Remote access app requested" in flags:
            report["recommendations"].append(
                "Do not install remote access apps at an unknown caller's request."
            )

        if "Threats or urgent pressure" in flags:
            report["recommendations"].append(
                "Do not act under pressure. Verify the claim independently."
            )

        if "Unexpected suspicious link" in flags:
            report["recommendations"].append(
                "Avoid opening unexpected links sent by unknown callers."
            )

        if not report["recommendations"]:
            report["recommendations"].append(
                "No suspicious behaviour was selected. Stay alert and verify unknown callers."
            )

        return report

    # ==========================================
    # PAGE DESIGN
    # ==========================================

    st.markdown("""
    <style>
    .phone-title {
        font-size: 30px;
        font-weight: 800;
        color: #00D9FF;
        margin-bottom: 5px;
    }

    .phone-subtitle {
        color: #AAB8C5;
        font-size: 14px;
        margin-bottom: 20px;
    }

    .phone-card {
        background: #101C2C;
        border: 1px solid #17445C;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
    }

    .phone-muted {
        color: #AAB8C5;
        font-size: 13px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="phone-title">📱 Phone Number Checker</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="phone-subtitle">'
        'International number validation and behaviour-based fraud awareness'
        '</div>',
        unsafe_allow_html=True
    )

    # ==========================================
    # INPUT SECTION
    # ==========================================

    st.subheader("🔍 Enter Phone Number")

    phone_input = st.text_input(
        "Phone Number",
        placeholder="+91 9876543210",
        key="phone_input"
    )

    region_options = {
        "India (+91)": "IN",
        "United States (+1)": "US",
        "United Kingdom (+44)": "GB",
        "Australia (+61)": "AU",
        "Canada (+1)": "CA",
        "Germany (+49)": "DE",
        "France (+33)": "FR",
        "Singapore (+65)": "SG",
        "UAE (+971)": "AE",
        "Pakistan (+92)": "PK",
        "Bangladesh (+880)": "BD",
        "Sri Lanka (+94)": "LK",
        "Nepal (+977)": "NP",
        "Other / Unknown": "ZZ"
    }

    selected_country = st.selectbox(
        "Default country (used when + country code is absent)",
        list(region_options.keys()),
        index=0
    )

    selected_region = region_options[selected_country]

    st.divider()

    # ==========================================
    # BEHAVIOUR CHECKLIST
    # ==========================================

    st.subheader("⚠️ Caller Behaviour Analysis")

    st.caption(
        "Select the behaviours observed during the call or conversation."
    )

    col1, col2 = st.columns(2)

    with col1:
        otp = st.checkbox("OTP requested unexpectedly")
        pin = st.checkbox("PIN or password requested")
        payment = st.checkbox("Payment or money transfer requested")
        impersonation = st.checkbox(
            "Impersonation of bank or government"
        )

    with col2:
        remote = st.checkbox("Remote access app requested")
        threats = st.checkbox("Threats or urgent pressure")
        link = st.checkbox("Unexpected suspicious link")

    behaviour_flags = []

    if otp:
        behaviour_flags.append("OTP requested unexpectedly")

    if pin:
        behaviour_flags.append("PIN or password requested")

    if payment:
        behaviour_flags.append("Payment or money transfer requested")

    if impersonation:
        behaviour_flags.append("Impersonation of bank or government")

    if remote:
        behaviour_flags.append("Remote access app requested")

    if threats:
        behaviour_flags.append("Threats or urgent pressure")

    if link:
        behaviour_flags.append("Unexpected suspicious link")

    # ==========================================
    # ANALYZE BUTTON
    # ==========================================

    if st.button(
        "🔎 Analyze Phone Number",
        type="primary",
        use_container_width=True
    ):

        if not phone_input.strip():
            st.error("Please enter a phone number.")

        else:
            report = analyze_phone_number(
                phone_input,
                selected_region,
                behaviour_flags
            )

            if "error" in report:
                st.error(report["error"])

            else:
                st.session_state.phone_latest_report = report

                st.session_state.phone_scan_history.insert(
                    0, report.copy()
                )

                st.success("Phone number analysis completed!")

    
    # ==========================================
    # DISPLAY RESULTS
    # ==========================================

    report = st.session_state.phone_latest_report

    if report:

        st.divider()
        st.subheader("📊 Analysis Results")

        # Risk level display
        if report["risk_level"] == "High":
            st.error("🔴 HIGH RISK — Suspicious behaviour detected")

        elif report["risk_level"] == "Medium":
            st.warning("🟠 MEDIUM RISK — Review the warning signs")

        else:
            st.success("🟢 LOW RISK — No major selected warning signs")

        # Risk metrics
        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Risk Score",
            f'{report["risk_score"]}/100'
        )

        c2.metric(
            "Risk Level",
            report["risk_level"]
        )

        c3.metric(
            "Number Valid",
            "Yes" if report["valid"] else "No"
        )

        st.progress(report["risk_score"] / 100)

        # ======================================
        # NUMBER INFORMATION
        # ======================================

        st.subheader("🌍 Number Information")

        st.markdown(
            f"""
            <div class="phone-card">
                <h3>{report["country_flag"]} {report["country"]}</h3>
                <p><b>Calling Code:</b> {report["country_code"]}</p>
                <p><b>International:</b> {report["international_format"]}</p>
                <p><b>National:</b> {report["national_format"]}</p>
                <p><b>E.164:</b> {report["e164_format"]}</p>
                <p><b>Number Type:</b> {report["number_type"]}</p>
                <p><b>Carrier:</b> {report["carrier"]}</p>
                <p><b>Possible Number:</b> {"Yes" if report["possible"] else "No"}</p>
                <p><b>Valid Number:</b> {"Yes" if report["valid"] else "No"}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        # ======================================
        # CALLER IDENTITY
        # ======================================

        st.subheader("👤 Caller Identity")

        st.info(
            "Owner Name: Unavailable\n\n"
            "No authorized identity provider is connected."
        )

        # ======================================
        # DETECTED WARNING SIGNS
        # ======================================

        st.subheader("🚨 Detected Warning Signs")

        if report["warnings"]:

            for warning in report["warnings"]:
                st.warning(warning)

        else:
            st.success("No selected warning signs were detected.")

        # ======================================
        # SAFETY RECOMMENDATIONS
        # ======================================

        st.subheader("🛡️ Safety Recommendations")

        for recommendation in report["recommendations"]:
            st.write("✔️", recommendation)

        # ======================================
        # DOWNLOAD REPORT
        # ======================================

        st.divider()
        st.subheader("📥 Download Analysis Report")

        json_report = json.dumps(
            report,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            "📥 Download JSON Report",
            data=json_report,
            file_name="CyberShield_Phone_Report.json",
            mime="application/json",
            use_container_width=True
        )


    # ==========================================
    # SCAN HISTORY
    # ==========================================

    st.divider()
    st.subheader("🕘 Phone Scan History")

    history = st.session_state.phone_scan_history

    if history:

        st.caption(f"Total scans: {len(history)}")

        for index, item in enumerate(history):

            with st.expander(
                f'{item["phone_number"]} | {item["risk_level"]} Risk'
            ):

                st.write("Date:", item["scan_time"])
                st.write("Country:", item["country"])
                st.write("Score:", f'{item["risk_score"]}/100')
                st.write("Number Type:", item["number_type"])

                if item["warnings"]:
                    st.write("Warnings:", ", ".join(item["warnings"]))
                else:
                    st.write("Warnings: None selected")

        if st.button("🗑️ Clear Phone Scan History"):

            st.session_state.phone_scan_history = []
            st.session_state.phone_latest_report = None
            st.rerun()

    else:
        st.info("No phone number scans available yet.")

    # ==========================================
    # DISCLAIMER
    # ==========================================

    st.divider()

    st.caption("""
    **CyberShield AI Disclaimer:**

    This tool checks phone-number formatting and numbering-plan validity
    and evaluates caller behaviours selected by the user.

    It does not verify the actual owner, detect live caller activity,
    authenticate caller ID, or access a verified spam/fraud database.
    Carrier information may be unavailable or outdated.

    A low risk score does not guarantee that a caller is safe.
    Scan history is stored in the current Streamlit session.
    """)





elif page == "UPI ID Checker":

    st.title("💳 CyberShield AI - Advanced UPI Security Analyzer")
    st.caption(
        "UPI validation | QR analysis | Fraud awareness | "
        "Risk assessment | Security reporting"
    )

    st.info(
        "This is a free educational demo. It does not connect to "
        "NPCI or bank databases. UPI format validation does not "
        "confirm account existence, identity or transaction safety."
    )

    # ==========================================
    # SESSION INITIALIZATION
    # ==========================================

    if "cybershield_upi_history" not in st.session_state:
        st.session_state.cybershield_upi_history = []

    if "cybershield_upi_latest" not in st.session_state:
        st.session_state.cybershield_upi_latest = None

    # ==========================================
    # UPI HANDLE HINTS
    # ==========================================

    handle_hints = {
        "ybl": "Commonly associated with PhonePe",
        "ibl": "Commonly associated with PhonePe",
        "axl": "Commonly associated with PhonePe",
        "okaxis": "Commonly associated with Google Pay",
        "okhdfcbank": "Commonly associated with Google Pay",
        "okicici": "Commonly associated with Google Pay",
        "oksbi": "Commonly associated with Google Pay",
        "paytm": "Commonly associated with Paytm",
        "apl": "Commonly associated with Amazon Pay",
        "upi": "Generic UPI handle"
    }

    # ==========================================
    # RISK INDICATORS
    # ==========================================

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

    suspicious_phrases = {
        "Asked for OTP": [
            "share your otp",
            "tell me your otp",
            "send otp",
            "give me your otp",
            "otp verification"
        ],
        "Asked for UPI PIN or password": [
            "share your upi pin",
            "tell me your pin",
            "share your password",
            "give me your upi pin"
        ],
        "Asked to enter PIN to receive money": [
            "enter pin to receive",
            "pin to get refund",
            "enter upi pin to receive money",
            "enter pin to receive money"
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

    # ==========================================
    # QR CODE READER
    # ==========================================

    def read_upi_qr(uploaded_file):

        try:
            image_bytes = uploaded_file.getvalue()

            image_array = np.frombuffer(
                image_bytes,
                dtype=np.uint8
            )

            image = cv2.imdecode(
                image_array,
                cv2.IMREAD_COLOR
            )

            if image is None:
                return None

            detector = cv2.QRCodeDetector()

            decoded_text, points, _ = detector.detectAndDecode(image)

            if decoded_text:
                return decoded_text

            return None

        except Exception:
            return None

    # ==========================================
    # UPI PAYLOAD EXTRACTION
    # ==========================================

    def extract_upi_details(payload):

        payload = payload.strip()

        if payload.lower().startswith("upi://"):

            parsed = urlparse(payload)

            params = parse_qs(parsed.query)

            upi_id = params.get("pa", [""])[0]
            payee_name = params.get("pn", [""])[0]

            amount = params.get("am", [""])[0]

            return {
                "upi_id": upi_id,
                "payee_name": payee_name,
                "amount": amount,
                "qr_type": "UPI Payment QR"
            }

        if "@" in payload and " " not in payload:

            return {
                "upi_id": payload,
                "payee_name": "",
                "amount": "",
                "qr_type": "UPI ID QR"
            }

        return {
            "upi_id": "",
            "payee_name": "",
            "amount": "",
            "qr_type": "Unrecognized QR content"
        }

    # ==========================================
    # INPUT SECTION
    # ==========================================

    st.divider()

    st.subheader("🔍 UPI Account Analysis")

    st.markdown("### 1. Enter UPI Information")

    with st.form("cybershield_advanced_upi_form"):

        upi_input = st.text_input(
            "UPI ID",
            placeholder="example@upi",
            help="Enter the UPI ID you want to examine."
        )

        st.markdown("### 📷 Scan UPI QR Code")

        uploaded_qr = st.file_uploader(
            "Upload a QR code image",
            type=["png", "jpg", "jpeg"],
            help="Upload an image containing a UPI QR code."
        )

        st.markdown("### 2. Report Suspicious Behaviour")

        st.caption(
            "Select only actions that actually occurred."
        )

        selected_behaviours = st.multiselect(
            "Suspicious activities",
            options=list(risk_indicators.keys())
        )

        conversation = st.text_area(
            "Optional: Paste suspicious message or describe the interaction",
            placeholder=(
                "Example: The caller asked me to share my OTP "
                "and approve a payment request..."
            ),
            height=120
        )

        analyze_button = st.form_submit_button(
            "🛡️ ANALYZE UPI ID",
            use_container_width=True
        )

    # ==========================================
    # ANALYSIS ENGINE
    # ==========================================

    if analyze_button:

        st.session_state.cybershield_upi_latest = None

        qr_details = {
            "upi_id": "",
            "payee_name": "",
            "amount": "",
            "qr_type": "Not uploaded"
        }

        qr_payload = ""

        if uploaded_qr is not None:

            qr_payload = read_upi_qr(uploaded_qr)

            if qr_payload:

                qr_details = extract_upi_details(qr_payload)

                if qr_details["upi_id"]:
                    st.success("UPI QR code decoded successfully.")

                else:
                    st.warning(
                        "QR code detected, but it does not contain "
                        "a recognized UPI payment address."
                    )

            else:
                st.warning(
                    "Could not read the uploaded QR code. "
                    "Try a clearer image."
                )

        # Use manually entered ID first.
        upi_id = upi_input.strip()

        if not upi_id and qr_details["upi_id"]:
            upi_id = qr_details["upi_id"].strip()

        if not upi_id:

            st.warning(
                "Please enter a UPI ID or upload a readable UPI QR code."
            )

        else:

            # ----------------------------------
            # FORMAT VALIDATION
            # ----------------------------------

            if len(upi_id) > 320:
                format_valid = False

            else:

                upi_pattern = (
                    r"[A-Za-z0-9][A-Za-z0-9._-]{0,254}"
                    r"@[A-Za-z0-9][A-Za-z0-9.-]{0,62}"
                )

                format_valid = bool(
                    re.fullmatch(upi_pattern, upi_id)
                )

            if "@" in upi_id:

                username, handle = upi_id.rsplit("@", 1)

            else:

                username = upi_id
                handle = ""

            # ----------------------------------
            # HANDLE INFORMATION
            # ----------------------------------

            handle_information = handle_hints.get(
                handle.lower(),
                "Provider not identified from available demo hints."
            )

            # ----------------------------------
            # BEHAVIOUR ANALYSIS
            # ----------------------------------

            detected_behaviours = set(selected_behaviours)

            message_lower = conversation.lower()

            for behaviour, phrases in suspicious_phrases.items():

                if any(
                    phrase in message_lower
                    for phrase in phrases
                ):

                    detected_behaviours.add(behaviour)

            risk_score = 0

            findings = []

            for behaviour in sorted(detected_behaviours):

                points = risk_indicators[behaviour]

                risk_score += points

                findings.append({
                    "Finding": behaviour,
                    "Risk Points": points,
                    "Evidence": "User-reported behaviour or message"
                })

            # ----------------------------------
            # RISK SCORE
            # ----------------------------------

            risk_score = min(risk_score, 100)

            if risk_score >= 60:

                risk_category = "HIGH"

            elif risk_score >= 25:

                risk_category = "MEDIUM"

            else:

                risk_category = "LOW"

            # ----------------------------------
            # FORMAT STATUS
            # ----------------------------------

            if format_valid:

                format_status = "Plausible format"

            else:

                format_status = "Invalid or unsupported format"

            # ----------------------------------
            # IDENTITY VERIFICATION
            # ----------------------------------

            identity_status = "Not verified"

            bank_name = "Unavailable"

            account_holder = "Unavailable"

            # QR payee name is user-supplied QR data.
            qr_payee_name = qr_details["payee_name"]

            # ----------------------------------
            # REPORT CREATION
            # ----------------------------------

            report = {
                "Project": "CyberShield AI",
                "Module": "Advanced UPI Security Analyzer",
                "Timestamp": datetime.now().isoformat(),
                "UPI_ID": upi_id,
                "Format_Status": format_status,
                "Username": username,
                "Handle": handle,
                "Handle_Information": handle_information,
                "Risk_Score": risk_score,
                "Risk_Category": risk_category,
                "Detected_Behaviours": sorted(
                    detected_behaviours
                ),
                "Findings": findings,
                "Identity_Verification": identity_status,
                "Account_Holder": account_holder,
                "Bank_Name": bank_name,
                "QR_Type": qr_details["qr_type"],
                "QR_Payee_Label": qr_payee_name,
                "QR_Amount": qr_details["amount"],
                "Limitations": [
                    "UPI format validation does not confirm account existence.",
                    "UPI handle hints do not verify the payment provider.",
                    "QR payee labels are not verified identities.",
                    "Account holder and bank information require an authorized provider.",
                    "Risk score is a rule-based educational assessment.",
                    "No live NPCI or bank fraud database is connected."
                ]
            }

            st.session_state.cybershield_upi_latest = report

            # ----------------------------------
            # SAVE HISTORY
            # ----------------------------------

            st.session_state.cybershield_upi_history.append(
                report
            )

    # ==========================================
    # DISPLAY RESULTS
    # ==========================================

    result = st.session_state.cybershield_upi_latest

    if result:

        st.divider()

        st.subheader("📊 UPI Security Analysis Results")

        # ----------------------------------
        # RISK STATUS
        # ----------------------------------

        if result["Risk_Category"] == "HIGH":

            st.error(
                "🔴 HIGH RISK — Serious warning indicators reported."
            )

        elif result["Risk_Category"] == "MEDIUM":

            st.warning(
                "🟠 MEDIUM RISK — Review the reported warning signs."
            )

        else:

            st.success(
                "🟢 LOW RISK SCORE — No strong warning indicators "
                "were identified from the supplied information."
            )

        # ----------------------------------
        # METRICS
        # ----------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Risk Score",
            f'{result["Risk_Score"]}/100'
        )

        col2.metric(
            "Risk Category",
            result["Risk_Category"]
        )

        col3.metric(
            "Format",
            "Plausible" if result["Format_Status"] == "Plausible format"
            else "Invalid"
        )

        st.progress(result["Risk_Score"] / 100)

        # ----------------------------------
        # UPI INFORMATION
        # ----------------------------------

        st.subheader("🔎 UPI Information")

        st.write("**UPI ID:**", result["UPI_ID"])

        st.write("**Username:**", result["Username"])

        st.write(
            "**UPI Handle:**",
            result["Handle"] or "Not detected"
        )

        st.write(
            "**Handle Information:**",
            result["Handle_Information"]
        )

        st.write(
            "**Format Status:**",
            result["Format_Status"]
        )

        # ----------------------------------
        # IDENTITY INFORMATION
        # ----------------------------------

        st.subheader("👤 Beneficiary Identity Verification")

        st.info(
            "Verification Status: Not verified\n\n"
            "Account Holder: Unavailable\n\n"
            "Bank Name: Unavailable\n\n"
            "No authorized bank verification provider is connected."
        )

        if result["QR_Payee_Label"]:

            st.caption(
                "QR Payee Label (unverified): "
                + result["QR_Payee_Label"]
            )

        # ----------------------------------
        # QR INFORMATION
        # ----------------------------------

        if result["QR_Type"] != "Not uploaded":

            st.subheader("📷 QR Code Information")

            st.write("**QR Type:**", result["QR_Type"])

            st.write(
                "**QR Amount:**",
                result["QR_Amount"] or "Not specified"
            )

            st.caption(
                "QR content is not proof of the recipient's identity."
            )

        # ----------------------------------
        # FINDINGS
        # ----------------------------------

        st.subheader("🚨 Detected Warning Signs")

        if result["Findings"]:

            st.dataframe(
                result["Findings"],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success(
                "No selected suspicious behaviour was detected."
            )

        # ----------------------------------
        # SAFETY RECOMMENDATIONS
        # ----------------------------------

        st.subheader("🛡️ Security Recommendations")

        safety_tips = [
            "Never share your UPI PIN, OTP or banking password.",
            "You do not need to enter your UPI PIN to receive money.",
            "Never approve an unknown collect request.",
            "Do not scan an unknown QR code to receive money.",
            "Never install remote-access applications at a caller's request.",
            "Verify the recipient name inside your trusted UPI app before paying.",
            "Check your actual bank statement instead of trusting screenshots.",
            "Report suspected financial fraud through official channels."
        ]

        for tip in safety_tips:

            st.markdown("✔️ " + tip)

        # ----------------------------------
        # JSON DOWNLOAD
        # ----------------------------------

        st.divider()

        st.subheader("📥 Download Analysis Report")

        json_report = json.dumps(
            result,
            indent=4,
            ensure_ascii=False
        )

        st.download_button(
            label="⬇️ Download JSON Report",
            data=json_report,
            file_name="CyberShield_UPI_Report.json",
            mime="application/json",
            use_container_width=True
        )

        # ----------------------------------
        # TEXT REPORT
        # ----------------------------------

        text_report = f"""
CYBERSHIELD AI
UPI SECURITY ANALYSIS REPORT

UPI ID: {result["UPI_ID"]}
Format: {result["Format_Status"]}
Handle: {result["Handle"]}
Handle Information: {result["Handle_Information"]}

Risk Score: {result["Risk_Score"]}/100
Risk Category: {result["Risk_Category"]}

Identity Verification: Not verified
Account Holder: Unavailable
Bank Name: Unavailable

Timestamp: {result["Timestamp"]}

DETECTED BEHAVIOURS:
{chr(10).join(result["Detected_Behaviours"]) if result["Detected_Behaviours"] else "No reported behaviours"}

DISCLAIMER:
This is an educational rule-based analysis.
It does not verify the account or identify its owner.
"""

        st.download_button(
            label="⬇️ Download Text Report",
            data=text_report,
            file_name="CyberShield_UPI_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

    # ==========================================
    # DETECTION HISTORY
    # ==========================================

    st.divider()

    st.subheader("📜 UPI Detection History")

    upi_history = st.session_state.cybershield_upi_history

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

        if st.button(
            "🗑️ Clear UPI History",
            use_container_width=True
        ):

            st.session_state.cybershield_upi_history = []

            st.session_state.cybershield_upi_latest = None

            st.rerun()

    else:

        st.info(
            "No UPI analysis history available yet."
        )

    # ==========================================
    # DISCLAIMER
    # ==========================================

    st.caption(
        "CyberShield AI | UPI Security Analyzer | "
        "Educational fraud-awareness system. "
        "Risk scores are heuristic assessments, not verified "
        "fraud determinations. No live bank or NPCI database "
        "verification is performed."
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
    "🛡️ CyberShield AI | Educational College Prototype.  "
)

st.caption(
    "Last opened: " + datetime.now().strftime("%d-%m-%Y")
)