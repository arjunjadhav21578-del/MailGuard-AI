import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.graph_objects as go
import plotly.express as px
import pdfplumber
import docx
import email
from email import policy
from email.parser import BytesParser
import io
import re
import os
from datetime import datetime

from preprocess import clean_text
from utils import (
    extract_urls,
    find_keywords,
    email_statistics,
    calculate_risk,
    get_risk_color
)
from file_handler import (
    read_txt,
    read_pdf,
    read_docx,
    read_eml
)
# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="MailGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# LOAD CSS
# -----------------------------

with open("styles.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# -----------------------------
# LOAD MODEL
# -----------------------------

@st.cache_resource
def load_model():

    model = joblib.load("models/phishing_model.pkl")
    vectorizer = joblib.load("models/vectorizer.pkl")

    return model, vectorizer

model, vectorizer = load_model()
# -----------------------------
# Prediction Function
# -----------------------------

def predict_email(email_text):
    """
    Predict whether an email is phishing or legitimate.
    Returns prediction, confidence, and probability.
    """

    cleaned = clean_text(email_text)

    vector = vectorizer.transform([cleaned])

    prediction = model.predict(vector)[0]

    probability = model.predict_proba(vector)[0]

    confidence = float(max(probability))

    return prediction, confidence, probability

# -----------------------------
# SESSION STATE
# -----------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# SIDEBAR
# -----------------------------

st.sidebar.title("🛡️ MailGuard AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Analyze Email",
        "History",
        "About"
    ]
)

st.sidebar.markdown("---")

st.sidebar.success("Model Loaded")

st.sidebar.metric(
    "Accuracy",
    "98.56%"
)

st.sidebar.metric(
    "Model",
    "Logistic Regression"
)

st.sidebar.metric(
    "Emails Scanned",
    len(st.session_state.history)
)

st.sidebar.markdown("---")

st.sidebar.info(
    "AI Powered Email Security"
)

# -----------------------------
# HEADER
# -----------------------------

st.markdown(
"""
<div class='main-title'>
🛡️ MailGuard AI
</div>

<div class='subtitle'>
AI-Powered Phishing Email Detection & Security Analysis Platform
</div>
""",
unsafe_allow_html=True
)
# ==========================================================
# ANALYZE EMAIL PAGE
# ==========================================================

if page == "Analyze Email":

    st.markdown("## 📧 Analyze Email")

    input_method = st.radio(
        "Choose Input Method",
        [
            "Paste Email",
            "Upload File"
        ],
        horizontal=True
    )

    email_text = ""

    # ------------------------
    # Paste Email
    # ------------------------

    if input_method == "Paste Email":

        email_text = st.text_area(
            "Paste Email Content",
            height=300,
            placeholder="Paste the email here..."
        )

    # ------------------------
    # Upload File
    # ------------------------

    else:

        uploaded_file = st.file_uploader(
            "Upload Email",
            type=[
                "txt",
                "pdf",
                "docx",
                "eml"
            ]
        )

        if uploaded_file:

            extension = uploaded_file.name.split(".")[-1].lower()

            if extension == "txt":

                email_text = read_txt(uploaded_file)

            elif extension == "pdf":

                email_text = read_pdf(uploaded_file)

            elif extension == "docx":

                email_text = read_docx(uploaded_file)

            elif extension == "eml":

                email_data = read_eml(uploaded_file)

                st.info(f"📨 From: {email_data['sender']}")
                st.info(f"📝 Subject: {email_data['subject']}")

                email_text = email_data["body"]

            if email_text.strip():

                st.markdown("### 📄 Email Preview")

                st.text_area(
                    "",
                    value=email_text,
                    height=300,
                    disabled=True
                )

            else:

                st.warning("Email body could not be extracted from this EML file.")

                # ------------------------
                # Preview
                # ------------------------

    if email_text:

        st.markdown("### 📄 Email Preview")

        st.text_area(
            "",
            value=email_text,
            height=250,
            disabled=True
        )

        st.success("Email Loaded Successfully")

        analyze = st.button(
            "🔍 Analyze Email",
            use_container_width=True
        )

        if analyze:

            with st.spinner("🔍 Analyzing email..."):

                prediction, confidence, probs = predict_email(email_text)

                urls = extract_urls(email_text)

                keywords = find_keywords(email_text)

                stats = email_statistics(email_text)

                risk_level, risk_score = calculate_risk(
                    confidence,
                    len(keywords),
                    len(urls)
                )

            st.divider()

           

            # =====================================================
            # RESULT CARDS
            # =====================================================

            col1, col2, col3 = st.columns(3)

            with col1:

                if prediction == 1:
                    st.error("## 🔴 PHISHING EMAIL")
                else:
                    st.success("## 🟢 LEGITIMATE EMAIL")

            with col2:

                st.metric(
                    label="Confidence",
                    value=f"{confidence*100:.2f}%"
                )

                st.progress(confidence)

            with col3:

                if risk_level == "HIGH":
                    st.error(f"### 🚨 {risk_level}")

                elif risk_level == "MEDIUM":
                    st.warning(f"### ⚠ {risk_level}")

                else:
                    st.success(f"### ✅ {risk_level}")

            st.markdown("---")

            # =====================================================
            # EMAIL STATISTICS
            # =====================================================

            st.subheader("📊 Email Statistics")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric(
                "Words",
                stats["Words"]
            )

            c2.metric(
                "Characters",
                stats["Characters"]
            )

            c3.metric(
                "URLs",
                stats["URLs"]
            )

            c4.metric(
                "Lines",
                stats["Lines"]
            )

            st.markdown("---")

            # =====================================================
            # SUSPICIOUS KEYWORDS
            # =====================================================

            st.subheader("⚠ Suspicious Keywords")

            if keywords:

                st.write("Detected Keywords:")

                for word in keywords:
                    st.markdown(f"- **{word}**")

            else:

                st.success("No suspicious keywords detected.")

            st.markdown("---")

            # =====================================================
            # URL DETECTION
            # =====================================================

            st.subheader("🌐 URLs Found")

            if urls:

                for url in urls:
                    st.code(url)

            else:

                st.success("No URLs Found")

            st.markdown("---")

            # =====================================================
            # SECURITY RECOMMENDATION
            # =====================================================

            st.subheader("🛡 Security Recommendation")

            if prediction == 1:

                st.error("""
        ### This email appears to be **Phishing**.

        Recommendations:

        - ❌ Do NOT click any links.
        - ❌ Do NOT download attachments.
        - ❌ Do NOT reply with personal information.
        - ✅ Verify the sender independently.
        - ✅ Report the email to your IT/Security team.
        """)

            else:

                st.success("""
        ### This email appears to be **Legitimate**.

        Recommendations:

        - ✅ No major phishing indicators detected.
        - ✅ Continue to verify unexpected requests.
        - ✅ Be cautious with attachments and links from unknown senders.
        """)

            st.markdown("---")
        # =====================================================
            # SAVE HISTORY
            # =====================================================
        
            st.session_state.history.append({
                "Time": datetime.now().strftime("%H:%M:%S"),
                "Prediction": "Phishing" if prediction == 1 else "Legitimate",
                "Confidence": round(confidence * 100, 2),
                "Risk": risk_level
            })    
# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.title("🛡️ MailGuard AI Dashboard")
    st.markdown("### AI Powered Phishing Email Detection System")

    total_scans = len(st.session_state.history)

    phishing_count = sum(
        1 for item in st.session_state.history
        if item["Prediction"] == "Phishing"
    )

    legitimate_count = total_scans - phishing_count

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "📧 Emails Scanned",
            total_scans
        )

    with col2:
        st.metric(
            "🚨 Phishing",
            phishing_count
        )

    with col3:
        st.metric(
            "✅ Legitimate",
            legitimate_count
        )

    with col4:
        st.metric(
            "🎯 Model Accuracy",
            "98.56%"
        )

    st.markdown("---")

    # ----------------------------
    # Charts
    # ----------------------------

    if total_scans > 0:

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            fig = px.pie(
                values=[phishing_count, legitimate_count],
                names=["Phishing", "Legitimate"],
                title="Prediction Distribution"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with chart_col2:

            df = pd.DataFrame(st.session_state.history)

            fig2 = px.bar(
                df,
                x="Prediction",
                color="Prediction",
                title="Prediction Count"
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.markdown("---")

        st.subheader("📜 Recent Scan History")

        st.dataframe(
            df.tail(10),
            use_container_width=True
        )

    else:

        st.info("No emails analyzed yet.")
    
if page == "History":

    st.title("📜 Scan History")

    if len(st.session_state.history) == 0:
        st.info("No scan history available.")
    else:
        df = pd.DataFrame(st.session_state.history)
        st.dataframe(df, use_container_width=True)    
# =====================================================
# ABOUT PAGE
# =====================================================

if page == "About":

    st.title("ℹ️ About MailGuard AI")

    st.markdown("""
# 🛡️ MailGuard AI

MailGuard AI is an AI-powered phishing email detection system that uses
Machine Learning and Natural Language Processing (NLP) to identify
phishing emails and help users stay protected.

---

## 🚀 Features

- 📧 Analyze pasted emails
- 📂 Upload TXT, PDF, DOCX and EML files
- 🤖 AI-powered phishing detection
- 🎯 Confidence score
- 🌐 URL detection
- ⚠️ Suspicious keyword detection
- 📊 Email statistics
- 📜 Scan history
- 📄 Download security report

---

## 🧠 Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF Vectorizer
- Logistic Regression
- Plotly
- Pandas
- Joblib

---

## 👨‍💻 Developed By

**Arjun Jadhav**

B.Tech Computer Science Engineering

MIT ADT University

---

### Version

MailGuard AI v1.0
""")
    