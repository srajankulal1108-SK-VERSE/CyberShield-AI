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


# ---------------- DESIGN ----------------

st.markdown("""
<style>

/* -------- MAIN BACKGROUND -------- */

.stApp {
    background: linear-gradient(
        135deg,
        #071426,
        #0b1e38,
        #102747
    );
    color: #e8f3ff;
}

/* -------- PAGE LAYOUT -------- */

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

/* -------- HEADINGS -------- */

h1, h2, h3 {
    color: #24d5ef !important;
}

p, label, li {
    color: #d5e6f5;
}

/* -------- BUTTON DESIGN -------- */

div.stButton > button {
    background: #08b9d5;
    color: #061626;
    border: none;
    border-radius: 9px;
    font-weight: bold;
    width: 100%;
    transition: background 0.3s ease,
                box-shadow 0.3s ease,
                transform 0.3s ease;
}

div.stButton > button:hover {
    background: #38e4fa;
    color: #061626;
    transform: translateY(-2px);
    box-shadow: 0 4px 14px rgba(34, 211, 238, 0.22);
}

/* -------- RESULT CARDS -------- */

.result-card {
    background: #102b49;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #20cce8;
}

/* -------- SMALL TEXT -------- */

.small-text {
    color: #91afc8;
    font-size: 13px;
}

/* -------- ANIMATION EFFECTS -------- */

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(14px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes gentleGlow {
    0%, 100% {
        box-shadow: 0 0 5px rgba(34, 211, 238, 0.08);
    }
    50% {
        box-shadow: 0 0 13px rgba(34, 211, 238, 0.18);
    }
}

/* -------- DASHBOARD FEATURE CARDS -------- */

.metric-card {
    width: 100%;
    height: 210px;
    min-height: 210px;
    box-sizing: border-box;

    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;

    text-align: center;
    padding: 22px 16px;
    margin-bottom: 18px;

    background: linear-gradient(
        145deg,
        #12345c,
        #102747
    );

    border: 1px solid rgba(34, 211, 238, 0.25);
    border-radius: 16px;

    animation: fadeInUp 0.65s ease both;
    transition: transform 0.3s ease,
                border-color 0.3s ease,
                box-shadow 0.3s ease;
}

.metric-card h2 {
    margin: 0 0 12px 0;
    font-size: 32px;
}

.metric-card h3 {
    color: #22d3ee;
    font-size: 19px;
    font-weight: 700;
    margin: 0 0 12px 0;
    line-height: 1.35;
}

.metric-card p {
    color: #d5e5f5;
    font-size: 14px;
    line-height: 1.5;
    margin: 0;
    max-width: 260px;
}

/* -------- CARD HOVER EFFECT -------- */

.metric-card:hover {
    transform: translateY(-5px);
    border-color: #22d3ee;
    box-shadow: 0 8px 22px rgba(34, 211, 238, 0.18);
}

/* -------- ACCESSIBILITY -------- */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation: none !important;
        transition: none !important;
    }
}

/* ==========================================
   CYBERSHIELD AI — GLOBAL ANIMATION SYSTEM
   ========================================== */

/* BACKGROUND ANIMATION */
.stApp {
    background: linear-gradient(
        135deg,
        #071426,
        #0b1e38,
        #102747,
        #071426
    );
    background-size: 300% 300%;
    animation: backgroundFlow 18s ease infinite;
}

@keyframes backgroundFlow {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* PAGE ENTRANCE */
@keyframes pageEnter {
    from {
        opacity: 0;
        transform: translateY(20px) scale(.985);
        filter: blur(3px);
    }
    to {
        opacity: 1;
        transform: translateY(0) scale(1);
        filter: blur(0);
    }
}

section.main > div {
    animation: pageEnter .7s ease-out both;
}

/* HEADINGS */
@keyframes headingReveal {
    from {
        opacity: 0;
        transform: translateX(-15px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

h1, h2, h3 {
    animation: headingReveal .65s ease both;
}

/* DASHBOARD CARDS */
@keyframes cardGlow {
    0%, 100% {
        box-shadow: 0 0 6px rgba(34,211,238,.08);
        border-color: rgba(34,211,238,.22);
    }
    50% {
        box-shadow: 0 0 18px rgba(34,211,238,.2);
        border-color: rgba(34,211,238,.65);
    }
}

@keyframes cardFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-3px); }
}

.metric-card {
    border: 1px solid rgba(34,211,238,.25);
    border-radius: 16px;
    animation:
        pageEnter .7s ease both,
        cardGlow 4s ease-in-out 1s infinite;
    transition: transform .3s ease, box-shadow .3s ease;
}

.metric-card:hover {
    transform: translateY(-7px) scale(1.02);
    box-shadow: 0 12px 28px rgba(34,211,238,.25);
}

/* BUTTONS */
div.stButton > button {
    border-radius: 10px;
    transition: all .3s ease;
    position: relative;
    overflow: hidden;
}

div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 5px 18px rgba(34,211,238,.3);
}

div.stButton > button:active {
    transform: scale(.96);
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    border-radius: 10px;
    transition: all .3s ease;
}

.stTextInput input:focus,
.stTextArea textarea:focus,
.stNumberInput input:focus {
    border-color: #22d3ee !important;
    box-shadow: 0 0 14px rgba(34,211,238,.25);
}

/* SELECT BOXES */
div[data-baseweb="select"] {
    transition: all .3s ease;
}

div[data-baseweb="select"]:hover {
    box-shadow: 0 0 10px rgba(34,211,238,.15);
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    border-right: 1px solid rgba(34,211,238,.15);
}

section[data-testid="stSidebar"] button {
    transition: all .25s ease;
    border-radius: 8px;
}

section[data-testid="stSidebar"] button:hover {
    transform: translateX(5px);
    background: rgba(34,211,238,.1);
}

/* RESULT CARDS */
.result-card {
    animation: pageEnter .6s ease-out both;
    transition: transform .3s ease, box-shadow .3s ease;
}

.result-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(34,211,238,.14);
}

/* ALERTS */
div[data-testid="stAlert"] {
    animation: pageEnter .5s ease-out both;
    border-radius: 12px;
}

/* TABS */
button[data-baseweb="tab"] {
    transition: all .25s ease;
}

button[data-baseweb="tab"]:hover {
    color: #22d3ee !important;
}

/* EXPANDERS */
details {
    border-radius: 10px;
    transition: all .3s ease;
}

details[open] {
    border-color: rgba(34,211,238,.5);
}

/* METRICS */
div[data-testid="stMetric"] {
    animation: pageEnter .65s ease both;
    transition: transform .3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
}

/* PROGRESS BAR */
.stProgress > div > div > div {
    transition: width .5s ease;
}

/* SCANNING EFFECT */
@keyframes scannerMove {
    0% { transform: translateX(-110%); }
    100% { transform: translateX(110%); }
}

.cyber-scanner {
    height: 3px;
    width: 100%;
    overflow: hidden;
    background: rgba(34,211,238,.12);
    border-radius: 10px;
    position: relative;
}

.cyber-scanner::after {
    content: "";
    position: absolute;
    width: 45%;
    height: 100%;
    background: #22d3ee;
    box-shadow: 0 0 12px #22d3ee;
    animation: scannerMove 1.5s linear infinite;
}

/* SMOOTH GENERAL CONTAINERS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    transition: border-color .3s ease, box-shadow .3s ease;
}

/* ACCESSIBILITY */
@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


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
st.sidebar.info(
    "Educational college prototype. "
    "Uses automated rule-based checks, not guaranteed fraud detection."
)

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

    st.subheader("📊 CyberShield AI - Security Dashboard")

    st.write(
        "Welcome to CyberShield AI! "
        "Monitor cyber fraud detection activities "
        "and explore intelligent security tools."
    )

    # ---------------- GET DETECTION HISTORY ----------------

    message_history = st.session_state.get("message_history", [])
    url_history = st.session_state.get("url_history", [])
    upi_history = st.session_state.get("cybershield_upi_history", [])

    # ---------------- CALCULATE STATISTICS ----------------

    total_messages = len(message_history)
    total_websites = len(url_history)
    total_upi_checks = len(upi_history)

    total_checks = (
        total_messages
        + total_websites
        + total_upi_checks
    )

    # Combine available detection records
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

    # ---------------- DETECTION STATISTICS ----------------

    st.markdown("### 📈 Detection Statistics")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Messages Checked", total_messages)

    with col2:
        st.metric("Websites Checked", total_websites)

    with col3:
        st.metric("UPI Checks", total_upi_checks)

    with col4:
        st.metric("Total Checks", total_checks)

    # ---------------- RISK SUMMARY ----------------

    st.markdown("### 🚨 Risk Detection Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🔴 High Risk", high_risk)

    with col2:
        st.metric("🟠 Medium Risk", medium_risk)

    with col3:
        st.metric("🟢 Low Risk", low_risk)

    # ---------------- FRAUD DETECTION CHART ----------------

    st.markdown("### 📊 Fraud Detection Overview")

    suspicious = high_risk + medium_risk

    if total_checks > 0:

        fig = go.Figure(
            data=[
                go.Pie(
                    labels=["High Risk", "Medium Risk", "Low Risk"],
                    values=[
                        high_risk,
                        medium_risk,
                        low_risk
                    ],
                    hole=0.55,
                    marker=dict(
                        colors=[
                            "#FF4B4B",
                            "#FFA500",
                            "#08B99F"
                        ],
                        line=dict(
                            color="#0b1e38",
                            width=3
                        )
                    ),
                    textinfo="label+percent",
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
            height=400,
            showlegend=True,
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            annotations=[
                dict(
                    text=f"<b>{total_checks}</b><br>Total Checks",
                    x=0.5,
                    y=0.5,
                    font=dict(
                        size=20,
                        color="white"
                    ),
                    showarrow=False
                )
            ],
            margin=dict(
                t=30,
                b=40,
                l=10,
                r=10
            )
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "No detection records available yet. "
            "Use the security tools to generate statistics."
        )

    st.success("🛡️ CyberShield AI security dashboard is active!")

    # ---------------- ALL SECURITY FEATURES ----------------

    st.divider()

    st.subheader("🔐 All CyberShield AI Security Tools")

    st.write(
        "Explore the available tools to identify "
        "possible cyber fraud warning signs."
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
            "Analyse UPI ID formats and reported payment scam behaviour."
        ),

        (
            "🛡️",
            "Cyber Awareness",
            "Learn about online fraud prevention and cyber safety."
        )
    ]

    # Display three feature cards per row
    for start in range(0, len(dashboard_features), 3):

        columns = st.columns(3)

        for column, feature in zip(
            columns,
            dashboard_features[start:start + 3]
        ):

            icon, title, description = feature

            with column:

                st.markdown(
                    f"""
                    <div class="metric-card">
                        <h2>{icon}</h2>
                        <h3>{title}</h3>
                        <p>{description}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.caption(
        "Use the application sidebar to open each security tool."
    )

    # ---------------- QUICK SECURITY TIPS ----------------

    st.divider()

    st.subheader("⚡ Quick Security Tips")

    col1, col2 = st.columns(2)

    with col1:

        st.success(
            "🔐 Never share your OTP, UPI PIN "
            "or banking password."
        )

        st.info(
            "🔍 Always verify payment requests "
            "before approving transactions."
        )

    with col2:

        st.warning(
            "🔗 Avoid clicking unknown links "
            "received through messages."
        )

        st.info(
            "📱 Never install remote-access apps "
            "at the request of unknown callers."
        )

    # ---------------- HOW CYBERSHIELD AI WORKS ----------------

    st.divider()

    st.subheader("⚙️ How CyberShield AI Works")

    st.markdown("""
    **Step 1:** Enter a suspicious message, website,
    phone number or UPI ID.

    **Step 2:** The selected security tool examines
    available information and warning patterns.

    **Step 3:** The system identifies possible
    suspicious indicators.

    **Step 4:** It calculates an explainable
    risk assessment where supported.

    **Step 5:** It displays findings and provides
    appropriate safety recommendations.
    """)

    # ---------------- SECURITY DISCLAIMER ----------------

    st.divider()

    st.caption(
        "CyberShield AI is an educational cyber fraud "
        "awareness and detection prototype. Risk scores "
        "are not proof of fraud. Detection results depend "
        "on available evidence and implemented checks."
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