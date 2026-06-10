import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="🧾",
    layout="wide"
)

st.title("🧾 Expense Tracker")
st.caption("Keep track of every rupee during your journey")

st.divider()

# ---------------------------------
# Session State
# ---------------------------------

if "expenses" not in st.session_state:
    st.session_state.expenses = []

# ---------------------------------
# Add Expense
# ---------------------------------

st.subheader("➕ Add New Expense")

col1, col2 = st.columns(2)

with col1:

    category = st.selectbox(
        "Category",
        [
            "🏨 Accommodation",
            "🍽 Food",
            "🚕 Transport",
            "🎟 Activities",
            "🛍 Shopping",
            "📦 Other"
        ]
    )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0,
        step=100
    )

with col2:

    description = st.text_input(
        "Description",
        placeholder="Example: Dinner at Beach Cafe"
    )

    date = st.date_input("Date")

if st.button("Add Expense"):

    st.session_state.expenses.append({

        "Date": str(date),
        "Category": category,
        "Description": description,
        "Amount": amount

    })

    st.success("Expense added successfully!")

st.divider()

# ---------------------------------
# Summary Metrics
# ---------------------------------

total = sum(item["Amount"] for item in st.session_state.expenses)

c1, c2, c3 = st.columns(3)

with c1:
    st.metric(
        "💰 Total Spent",
        f"₹{total:,}"
    )

with c2:
    st.metric(
        "🧾 Transactions",
        len(st.session_state.expenses)
    )

with c3:
    average = total / len(st.session_state.expenses) if st.session_state.expenses else 0

    st.metric(
        "📊 Average",
        f"₹{average:.0f}"
    )

st.divider()

# ---------------------------------
# Filter
# ---------------------------------

selected = st.selectbox(

    "Filter Category",

    [

        "All",

        "🏨 Accommodation",

        "🍽 Food",

        "🚕 Transport",

        "🎟 Activities",

        "🛍 Shopping",

        "📦 Other"

    ]

)

# ---------------------------------
# Table
# ---------------------------------

if st.session_state.expenses:

    df = pd.DataFrame(st.session_state.expenses)

    if selected != "All":

        df = df[df["Category"] == selected]

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info("No expenses added yet.")

st.divider()

# ---------------------------------
# Expense Breakdown
# ---------------------------------

st.subheader("📈 Category Summary")

if st.session_state.expenses:

    summary = pd.DataFrame(
        st.session_state.expenses
    )

    summary = summary.groupby("Category")["Amount"].sum()

    st.bar_chart(summary)

else:

    st.write("Add expenses to view insights.")

st.divider()

# ---------------------------------
# AI Suggestions
# ---------------------------------

st.subheader("🤖 Smart Saving Tips")

st.success("🍜 Eat at local restaurants to reduce food costs.")

st.success("🚆 Use public transport instead of taxis.")

st.success("🎫 Book attractions online for discounts.")

st.success("🏨 Compare hotel prices before booking.")

st.divider()

# ---------------------------------
# Reset
# ---------------------------------

if st.button("🗑 Clear All Expenses"):

    st.session_state.expenses = []

    st.success("Expense history cleared!")

st.caption("Track every expense and travel stress-free ✈️")