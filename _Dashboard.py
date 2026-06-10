import streamlit as st

st.set_page_config(page_title="Dashboard", page_icon="🌍", layout="wide")

# -----------------------------
# Header
# -----------------------------

st.title("📊 Travel Dashboard")
st.caption("Your travel insights at a glance")

st.write("")

# -----------------------------
# Metrics
# -----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="✈️ Trips Planned",
        value="12",
        delta="+2 this month"
    )

with col2:
    st.metric(
        label="🌍 Countries",
        value="8",
        delta="+1"
    )

with col3:
    st.metric(
        label="💰 Money Saved",
        value="₹18,500",
        delta="12%"
    )

with col4:
    st.metric(
        label="⭐ Travel Score",
        value="96%"
    )

st.divider()

# -----------------------------
# Quick Actions
# -----------------------------

st.subheader("⚡ Quick Actions")

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown("""
    <div class='card'>
        <h3>🤖 AI Planner</h3>
        <p>Create a personalized itinerary instantly.</p>
    </div>
    """, unsafe_allow_html=True)

    st.button("Plan a Trip")

with c2:

    st.markdown("""
    <div class='card'>
        <h3>☀️ Smart Weather</h3>
        <p>Check weather before you travel.</p>
    </div>
    """, unsafe_allow_html=True)

    st.button("View Weather")

with c3:

    st.markdown("""
    <div class='card'>
        <h3>💰 Budget Tracker</h3>
        <p>Manage expenses efficiently.</p>
    </div>
    """, unsafe_allow_html=True)

    st.button("Open Budget")

st.divider()

# -----------------------------
# Upcoming Trip
# -----------------------------

left, right = st.columns([2, 1])

with left:

    st.subheader("🗓 Upcoming Trip")

    st.info("""
### Bali Adventure

📍 Destination : Bali, Indonesia

📅 Duration : 5 Days

💵 Budget : ₹55,000

🎒 Travelers : 2

🌤 Weather : Sunny • 29°C
""")

with right:

    st.subheader("📈 Budget")

    st.progress(65)

    st.write("Spent: **₹35,000**")
    st.write("Remaining: **₹20,000**")

st.divider()

# -----------------------------
# Travel Inspiration
# -----------------------------

st.subheader("✨ Travel Inspiration")

a, b, c = st.columns(3)

with a:

    st.markdown("""
<div class='card'>
<h3>🏝 Maldives</h3>

Perfect for beaches,
honeymoon and luxury stays.

⭐⭐⭐⭐⭐
</div>
""", unsafe_allow_html=True)

with b:

    st.markdown("""
<div class='card'>
<h3>🏔 Switzerland</h3>

Snowy mountains,
beautiful lakes and trains.

⭐⭐⭐⭐⭐
</div>
""", unsafe_allow_html=True)

with c:

    st.markdown("""
<div class='card'>
<h3>🗼 Japan</h3>

Cherry blossoms,
technology and culture.

⭐⭐⭐⭐⭐
</div>
""", unsafe_allow_html=True)

st.divider()

# -----------------------------
# Recent Activity
# -----------------------------

st.subheader("📝 Recent Activity")

st.success("✅ Goa itinerary generated")

st.success("✅ Budget updated")

st.success("✅ Packing checklist completed")

st.success("✅ Weather checked for Bali")

st.write("")

st.caption("Made with ❤️ using TripGenie AI")