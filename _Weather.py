import streamlit as st

st.set_page_config(
    page_title="Smart Weather",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Smart Weather")
st.caption("Weather-based travel recommendations")

st.divider()

# ----------------------------------
# Search
# ----------------------------------

col1, col2 = st.columns([4, 1])

with col1:
    city = st.text_input(
        "📍 Destination",
        placeholder="Enter city name"
    )

with col2:
    st.write("")
    st.write("")
    search = st.button("Check Weather")

st.divider()

# ----------------------------------
# Dummy Data
# ----------------------------------

temperature = 28
condition = "Sunny"
humidity = 72
wind = 12
rain = "10%"

# ----------------------------------
# Weather Cards
# ----------------------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "🌡️ Temperature",
        f"{temperature}°C"
    )

with c2:
    st.metric(
        "☀️ Condition",
        condition
    )

with c3:
    st.metric(
        "💧 Humidity",
        f"{humidity}%"
    )

with c4:
    st.metric(
        "🌬️ Wind",
        f"{wind} km/h"
    )

st.divider()

# ----------------------------------
# Recommendations
# ----------------------------------

left, right = st.columns(2)

with left:

    st.subheader("🧳 Travel Advice")

    st.success("✅ Perfect day for sightseeing")

    st.success("✅ Light clothing recommended")

    st.success("✅ Carry sunscreen")

    st.success("✅ Ideal for outdoor activities")

with right:

    st.subheader("🎒 Packing Suggestions")

    st.info("""
👕 Cotton T-Shirts

🕶️ Sunglasses

🧴 Sunscreen

💧 Water Bottle

🧢 Hat

📱 Power Bank
""")

st.divider()

# ----------------------------------
# Best Activities
# ----------------------------------

st.subheader("✨ Best Activities Today")

a, b, c = st.columns(3)

with a:

    st.markdown("""
<div class="card">

### 🏖 Beach Visit

Enjoy clear skies and warm weather.

⭐⭐⭐⭐⭐

</div>
""", unsafe_allow_html=True)

with b:

    st.markdown("""
<div class="card">

### 🚶 City Walk

Comfortable weather for exploring.

⭐⭐⭐⭐⭐

</div>
""", unsafe_allow_html=True)

with c:

    st.markdown("""
<div class="card">

### 📸 Photography

Excellent natural lighting.

⭐⭐⭐⭐⭐

</div>
""", unsafe_allow_html=True)

st.divider()

# ----------------------------------
# Weather Summary
# ----------------------------------

st.subheader("📋 Weather Summary")

st.write(f"""
**Destination:** {city if city else "Your Destination"}

**Temperature:** {temperature}°C

**Condition:** {condition}

**Humidity:** {humidity}%

**Rain Probability:** {rain}

**Wind Speed:** {wind} km/h
""")

st.divider()

st.caption("Travel smarter with real-time weather insights 🌍")