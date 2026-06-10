import streamlit as st

st.set_page_config(
    page_title="TripGenie AI",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

with open("assets/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

st.markdown("""

<div class='hero'>

<h1>🌅 TripGenie AI</h1>

<h3>Plan • Explore • Save • Travel</h3>

<p>

Generate personalized itineraries,
discover hidden gems,
track your budget,
check live weather,
and travel smarter with AI.

</p>

</div>

""",unsafe_allow_html=True)

col1,col2,col3,col4=st.columns(4)

with col1:
    st.metric("Trips Planned","15")

with col2:
    st.metric("Countries","8")

with col3:
    st.metric("Budget Saved","₹12k")

with col4:
    st.metric("AI Score","98%")

st.markdown("## ✨ Features")

c1,c2,c3=st.columns(3)

with c1:
    st.markdown("""
<div class='card'>
<h2>🤖 AI Planner</h2>

Create personalized itineraries instantly.

</div>
""",unsafe_allow_html=True)

with c2:
    st.markdown("""
<div class='card'>
<h2>🌤 Smart Weather</h2>

Travel recommendations based on live weather.

</div>
""",unsafe_allow_html=True)

with c3:
    st.markdown("""
<div class='card'>
<h2>💰 Budget Tracking</h2>

Visualize spending and optimize costs.

</div>
""",unsafe_allow_html=True)

st.divider()

st.info("🚀 Navigate using the sidebar to start planning your trip.")