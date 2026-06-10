import streamlit as st

st.set_page_config(page_title="AI Trip Planner", page_icon="✈️", layout="wide")

st.title("✈️ AI Trip Planner")
st.caption("Create a personalized travel itinerary in seconds")

st.divider()

# -----------------------------
# Inputs
# -----------------------------

col1, col2 = st.columns(2)

with col1:

    destination = st.text_input(
        "📍 Destination",
        placeholder="e.g. Bali"
    )

    start_date = st.date_input("📅 Start Date")

    budget = st.number_input(
        "💰 Budget (₹)",
        min_value=1000,
        value=50000,
        step=1000
    )

with col2:

    days = st.slider(
        "🗓 Trip Duration",
        1,
        14,
        5
    )

    travelers = st.selectbox(
        "👥 Travelers",
        ["Solo", "Couple", "Family", "Friends"]
    )

    style = st.selectbox(
        "🎒 Travel Style",
        [
            "Adventure",
            "Luxury",
            "Budget",
            "Relaxation",
            "Nature",
            "Food & Culture"
        ]
    )

st.write("")

generate = st.button("✨ Generate AI Itinerary")

st.divider()

# -----------------------------
# Result
# -----------------------------

if generate:

    st.success("Your personalized itinerary is ready!")

    st.markdown(f"""
<div class="card">

## 🌍 {destination if destination else "Your Dream Destination"}

**Duration:** {days} Days

**Travel Style:** {style}

**Travelers:** {travelers}

**Estimated Budget:** ₹{budget:,}

</div>
""", unsafe_allow_html=True)

    st.write("")

    itinerary = [

        (
            "Day 1",
            "Arrival • Hotel Check-in • Local Market • Sunset View"
        ),

        (
            "Day 2",
            "City Tour • Museum • Local Lunch • Shopping"
        ),

        (
            "Day 3",
            "Nature Exploration • Adventure Activities • Night Walk"
        ),

        (
            "Day 4",
            "Hidden Gems • Local Café • Cultural Experience"
        ),

        (
            "Day 5",
            "Relax • Beach • Souvenir Shopping • Departure"
        )

    ]

    for day, plan in itinerary[:days]:

        with st.expander(day, expanded=True):

            st.write(plan)

    st.divider()

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("🏨 Hotels Suggested", "15")

    with c2:
        st.metric("🍽 Restaurants", "24")

    with c3:
        st.metric("📍 Attractions", "18")

    st.divider()

    st.subheader("💡 AI Travel Tips")

    st.info("""
✔ Book attractions early.

✔ Carry local currency.

✔ Download offline maps.

✔ Keep a power bank handy.

✔ Try authentic local food.
""")

else:

    st.markdown("""
<div class="card">

### 🤖 Ready to Plan?

Fill in your destination, budget and travel style.

Click **Generate AI Itinerary** to receive a personalized travel plan.

</div>
""", unsafe_allow_html=True)