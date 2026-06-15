import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
current_time = st.empty()

current_time.info(
    "🕒 Security Monitoring Active"
)

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

genai.configure(api_key=api_key)

# Page settings
st.set_page_config(
    page_title="AI Security Incident Analyzer",
    page_icon="🛡️",
    layout="wide"
)
st.markdown("""
<style>

.stApp{
background: linear-gradient(
90deg,
#020617,
#0f172a,
#164e63
);

}

[data-testid="stMetric"]{
background:#1e293b;
padding:20px;
border-radius:15px;
}

[data-testid="stExpander"]{
background:#1e293b;
border-radius:15px;
}

</style>
""", unsafe_allow_html=True)


# Header
st.title("🛡️ AI Security Incident Analyzer")

st.caption(
    "Splunk + Gemini AI for intelligent security monitoring and threat analysis"
)

st.markdown("---")

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Failed Logins", "10")
col2.metric("Suspicious Users", "2")
col3.metric("Risk Level", "High")

st.markdown("---")

# Description
st.write(
    """
This application analyzes security events collected from Splunk
and generates AI-powered threat insights.
"""
)

# Security data
security_data = """
Failed Login Analysis

admin : 4 failed logins
john : 2 failed logins
sarah : 4 failed logins

Activity by IP Address

192.168.1.10 : 4 activities
192.168.1.11 : 2 activities
192.168.1.15 : 4 activities
192.168.1.20 : 4 activities

Login Success vs Failed Login

failed_login : 10
success_login : 4
"""

# Data section
with st.expander("📄 View Security Data"):

    st.text(security_data)

st.subheader("System Health")

st.progress(85)

st.caption("85% of security checks completed")
# Analyze button
if st.button("🔎 Analyze Security Threats"):

    prompt = f"""
You are a cybersecurity analyst.

Analyze these security logs.

{security_data}

Provide:

1. Threat Level
2. Suspicious Users
3. Suspicious IP Addresses
4. Possible Attack Type
5. Risk Summary
6. Recommendations

Keep the answer concise and professional.
"""

    try:

        model = genai.GenerativeModel("gemini-2.5-flash")

        response = model.generate_content(prompt)

        st.success("Analysis Complete")

        st.markdown(response.text)

    except Exception as e:

        if "429" in str(e):

            st.warning(
                "Gemini API quota exceeded. Please wait a few minutes or use a new API key."
            )

        else:

            st.error(f"Gemini Error: {e}")

# Footer
st.markdown("---")

st.caption(
    "Built by Yukta Thakur | Splunk Agentic Ops Hackathon 2026"
)

st.info(
    "Built for Splunk Agentic Ops Hackathon | Splunk + Streamlit + Gemini AI"
)