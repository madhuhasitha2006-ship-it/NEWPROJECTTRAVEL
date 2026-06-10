import streamlit as st

st.set_page_config(
    page_title="Packing Assistant",
    page_icon="🎒",
    layout="wide"
)

st.title("🎒 Smart Packing Assistant")
st.caption("Never forget an essential item again.")

st.divider()

# ---------------------------------------
# User Inputs
# ---------------------------------------

col1, col2 = st.columns(2)

with col1:

    destination = st.text_input(
        "📍 Destination",
        placeholder="e.g. Bali"
    )

    duration = st.slider(
        "🗓 Trip Duration (Days)",
        1,
        30,
        5
    )

with col2:

    weather = st.selectbox(
        "🌤 Expected Weather",
        [
            "Sunny",
            "Rainy",
            "Cold",
            "Snow",
            "Mixed"
        ]
    )

    travel_type = st.selectbox(
        "✈ Travel Type",
        [
            "Adventure",
            "Luxury",
            "Business",
            "Family",
            "Backpacking"
        ]
    )

st.divider()

# ---------------------------------------
# Essentials
# ---------------------------------------

st.subheader("✅ Travel Essentials")

essentials = [
    "🛂 Passport / ID",
    "💳 Wallet & Cards",
    "📱 Mobile Phone",
    "🔋 Power Bank",
    "🔌 Charger",
    "🎧 Earphones",
    "💊 Basic Medicines"
]

for item in essentials:
    st.checkbox(item)

st.divider()

# ---------------------------------------
# Clothing
# ---------------------------------------

st.subheader("👕 Clothing Suggestions")

if weather == "Sunny":

    clothes = [
        "👕 Cotton T-Shirts",
        "🩳 Shorts",
        "🕶 Sunglasses",
        "🧢 Hat",
        "🧴 Sunscreen"
    ]

elif weather == "Rainy":

    clothes = [
        "☔ Umbrella",
        "🧥 Rain Jacket",
        "👟 Waterproof Shoes",
        "🎒 Waterproof Bag Cover"
    ]

elif weather == "Cold":

    clothes = [
        "🧥 Jacket",
        "🧤 Gloves",
        "🧣 Scarf",
        "🧦 Warm Socks"
    ]

elif weather == "Snow":

    clothes = [
        "🥾 Snow Boots",
        "🧥 Heavy Jacket",
        "🧤 Thermal Gloves",
        "🧢 Wool Cap"
    ]

else:

    clothes = [
        "👕 Casual Wear",
        "🧥 Light Jacket",
        "👟 Comfortable Shoes"
    ]

for item in clothes:
    st.checkbox(item)

st.divider()

# ---------------------------------------
# Smart Recommendations
# ---------------------------------------

st.subheader("🤖 AI Recommendations")

left, right = st.columns(2)

with left:

    st.success("📷 Carry a camera for memorable moments.")

    st.success("💧 Keep a reusable water bottle.")

    st.success("📱 Download offline maps.")

with right:

    st.success("💵 Carry some local cash.")

    st.success("🎫 Save digital copies of tickets.")

    st.success("📍Share your itinerary with family.")

st.divider()

# ---------------------------------------
# Trip Summary
# ---------------------------------------

st.subheader("🌍 Trip Summary")

st.info(f"""

**Destination:** {destination if destination else "Not Selected"}

**Duration:** {duration} Days

**Weather:** {weather}

**Travel Style:** {travel_type}

""")

st.divider()

# ---------------------------------------
# Progress
# ---------------------------------------

st.subheader("🎯 Packing Progress")

progress = st.slider(
    "Packing Completed",
    0,
    100,
    35
)

st.progress(progress / 100)

if progress == 100:

    st.success("🎉 You're all packed and ready to travel!")

elif progress >= 70:

    st.info("👍 Almost done!")

else:

    st.warning("🧳 Start packing early to avoid last-minute stress.")

st.divider()

st.caption("Pack light • Travel far • Make memories ✈️🌍")