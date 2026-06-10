import streamlit as st

st.set_page_config(
    page_title="Budget Planner",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Budget Planner")
st.caption("Plan your travel expenses smartly")

st.divider()

# -----------------------------------
# Session State
# -----------------------------------

if "budget" not in st.session_state:
    st.session_state.budget = 50000

if "spent" not in st.session_state:
    st.session_state.spent = 0

# -----------------------------------
# Budget Input
# -----------------------------------

col1, col2 = st.columns(2)

with col1:

    total_budget = st.number_input(
        "Total Trip Budget (₹)",
        min_value=1000,
        value=st.session_state.budget,
        step=1000
    )

    st.session_state.budget = total_budget

with col2:

    spent = st.number_input(
        "Current Spending (₹)",
        min_value=0,
        value=st.session_state.spent,
        step=500
    )

    st.session_state.spent = spent

remaining = total_budget - spent

progress = 0

if total_budget > 0:
    progress = min(spent / total_budget, 1.0)

st.divider()

# -----------------------------------
# Metrics
# -----------------------------------

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "💵 Total Budget",
        f"₹{total_budget:,}"
    )

with c2:
    st.metric(
        "💳 Spent",
        f"₹{spent:,}"
    )

with c3:
    st.metric(
        "💚 Remaining",
        f"₹{remaining:,}"
    )

st.divider()

# -----------------------------------
# Progress
# -----------------------------------

st.subheader("Budget Usage")

st.progress(progress)

st.write(f"**{progress*100:.0f}% of your budget has been used.**")

st.divider()

# -----------------------------------
# Expense Breakdown
# -----------------------------------

st.subheader("Expense Allocation")

hotel = st.slider("🏨 Accommodation", 0, 100, 35)
food = st.slider("🍽 Food", 0, 100, 20)
transport = st.slider("🚕 Transport", 0, 100, 15)
shopping = st.slider("🛍 Shopping", 0, 100, 10)
activities = st.slider("🎟 Activities", 0, 100, 20)

st.divider()

# -----------------------------------
# Budget Tips
# -----------------------------------

st.subheader("💡 AI Budget Tips")

if progress < 0.5:

    st.success("""
✅ You're spending wisely.

✔ Explore local transport.

✔ Book tickets in advance.

✔ Look for combo attraction passes.
""")

elif progress < 0.8:

    st.warning("""
⚠ You're approaching your budget.

✔ Reduce shopping expenses.

✔ Prefer local restaurants.

✔ Compare hotel prices.
""")

else:

    st.error("""
🚨 Budget limit almost reached!

✔ Avoid unnecessary purchases.

✔ Use public transport.

✔ Track every expense carefully.
""")

st.divider()

# -----------------------------------
# Travel Saving Tips
# -----------------------------------

st.subheader("🌍 Smart Saving Tips")

left, right = st.columns(2)

with left:

    st.info("""
🏨 Book hotels early

🚆 Use public transport

🍜 Eat local food

🎫 Buy attraction passes
""")

with right:

    st.info("""
💳 Carry a travel card

📱 Use offline maps

🎁 Shop from local markets

💰 Keep emergency cash
""")

st.divider()

# -----------------------------------
# Summary
# -----------------------------------

st.subheader("📊 Trip Summary")

st.write(f"""
**Total Budget:** ₹{total_budget:,}

**Spent:** ₹{spent:,}

**Remaining:** ₹{remaining:,}

**Budget Health:** {"🟢 Excellent" if progress < 0.5 else "🟡 Moderate" if progress < 0.8 else "🔴 Critical"}
""")

st.caption("Travel smarter. Spend wiser. 🌍✈️")