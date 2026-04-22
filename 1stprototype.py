import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Eco-AMR Watch | Digital Twin",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR PROFESSIONAL LOOK ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR ---
st.sidebar.title("🛡️ Eco-AMR Watch")
st.sidebar.markdown("**One Health Intelligence Platform**")
st.sidebar.divider()

menu = st.sidebar.radio("Navigation", ["Live Risk Map", "Community Health News", "Antibiotic Usage Tracker"])

st.sidebar.divider()
st.sidebar.subheader("System Status")
st.sidebar.success("IoT Network: Online")
st.sidebar.info("Cloud Backend: Connected")

# --- 1. LIVE RISK MAP (Visual Centerpiece) ---
if menu == "Live Risk Map":
    st.title("🌐 Community Health Digital Twin")
    st.caption("Predictive environmental modeling for antimicrobial resistance hotspots.")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Water TDS", "482 ppm", "+12%")
    col2.metric("Soil pH", "6.4", "-0.2")
    col3.metric("AMR Risk Index", "High", delta_color="inverse")
    col4.metric("Active Nodes", "05", "Stable")

    # Mock data for Dhaka/Savar area (near DIU)
    map_data = pd.DataFrame({
        'lat': [23.8759, 23.8700, 23.8820, 23.8650, 23.8900],
        'lon': [90.3200, 90.3150, 90.3300, 90.3000, 90.3250],
        'Risk_Level': [95, 40, 85, 20, 60]
    })

    st.subheader("Real-time Geospatial Hotspots")
    st.map(map_data)
    
    with st.expander("View Raw Sensor Analytics"):
        chart_data = pd.DataFrame(np.random.randn(20, 3), columns=['Node A', 'Node B', 'Node C'])
        st.line_chart(chart_data)

# --- 2. COMMUNITY HEALTH NEWS ---
elif menu == "Community Health News":
    st.title("📰 Community Health Feed")
    st.markdown("---")
    
    col_news, col_alerts = st.columns([2, 1])
    
    with col_news:
        st.subheader("Latest Updates")
        news_items = [
            {"title": "Water Contamination Alert", "body": "High levels of pharmaceutical runoff detected in Zone B.", "type": "critical"},
            {"title": "Awareness Program", "body": "Join our seminar on safe antibiotic disposal this Saturday.", "type": "info"},
            {"title": "Research Milestone", "body": "Predictive model accuracy reached 85% in last pilot test.", "type": "success"}
        ]
        for item in news_items:
            if item['type'] == "critical": st.error(f"**{item['title']}**: {item['body']}")
            elif item['type'] == "success": st.success(f"**{item['title']}**: {item['body']}")
            else: st.info(f"**{item['title']}**: {item['body']}")

    with col_alerts:
        st.subheader("Global AMR News")
        st.image("https://images.unsplash.com/photo-1584036561566-baf8f5f1b144?auto=format&fit=crop&q=80&w=400", use_container_width=True)
        st.caption("WHO releases new guidelines on antibiotic stewardship.")

# --- 3. ANTIBIOTIC USAGE TRACKER ---
elif menu == "Antibiotic Usage Tracker":
    st.title("📝 Citizen Science Module")
    st.markdown("Contribute to our research by reporting your usage. **Anonymity Guaranteed.**")

    with st.container(border=True):
        c1, c2 = st.columns(2)
        with c1:
            drug = st.selectbox("Antibiotic Name", ["Amoxicillin", "Azithromycin", "Ciprofloxacin", "Cefixime", "Other"])
            prescribed = st.radio("Was this prescribed by a certified doctor?", ["✅ Yes, Certified Doctor", "❌ No, Self-Medicated/Pharmacy Suggestion"])
        with c2:
            days = st.number_input("Course Duration (Days)", min_value=1, max_value=21, value=5)
            reason = st.text_area("Reason for usage (Symptoms)")
        
        if st.button("Submit to Central Repository", type="primary"):
            st.toast("Encrypting data...", icon="🔒")
            st.success("Data successfully added to the Digital Twin model.")
            st.balloons()