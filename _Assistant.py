import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="AI Travel Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 TripGenie AI Assistant")
st.caption("Your personal travel companion")

st.divider()

# ---------------------------------
# Session State
# ---------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Hi! I'm TripGenie AI. Ask me anything about travel, budgets, packing or destinations!"
        }
    ]

# ---------------------------------
# Quick Questions
# ---------------------------------

st.subheader("⚡ Quick Questions")

c1, c2, c3, c4 = st.columns(4)

quick = None

with c1:
    if st.button("🏝 Best Beaches"):
        quick = "Best beaches"

with c2:
    if st.button("💰 Save Money"):
        quick = "Budget tips"

with c3:
    if st.button("🎒 Packing Tips"):
        quick = "Packing tips"

with c4:
    if st.button("🍜 Local Food"):
        quick = "Local food"

# ---------------------------------
# Chat Messages
# ---------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask TripGenie AI...")

if quick:
    prompt = quick

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.write(prompt)

    prompt_lower = prompt.lower()

    if "beach" in prompt_lower:

        response = """
🏝 Top Beach Destinations

• Maldives 🇲🇻
• Bali 🇮🇩
• Goa 🇮🇳
• Phuket 🇹🇭
• Santorini 🇬🇷

Best time: November – March
"""

    elif "budget" in prompt_lower:

        response = """
💰 Smart Budget Tips

✅ Book flights early

✅ Use public transport

✅ Stay in local homestays

✅ Eat at local restaurants

✅ Travel during off-season
"""

    elif "packing" in prompt_lower:

        response = """
🎒 Packing Checklist

✔ Passport

✔ Charger

✔ Power Bank

✔ Comfortable Shoes

✔ Sunscreen

✔ Water Bottle
"""

    elif "food" in prompt_lower:

        response = """
🍜 Must Try Foods

🇮🇹 Italy → Pizza & Pasta

🇯🇵 Japan → Sushi & Ramen

🇮🇳 India → Street Food

🇹🇭 Thailand → Pad Thai

🇲🇽 Mexico → Tacos
"""

    else:

        response = f"""
✨ TripGenie Suggestion

For **{prompt}**, I recommend:

📍 Research local attractions

🌤 Check weather beforehand

💰 Plan a daily budget

🎒 Carry travel essentials

📸 Explore hidden gems and local experiences.

Have a wonderful trip! ✈️
"""

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.write(response)

st.divider()

# ---------------------------------
# Travel Tips
# ---------------------------------

st.subheader("🌍 Travel Tip of the Day")

tips = [

    "💧 Stay hydrated while travelling.",

    "📱 Download offline maps before your trip.",

    "💳 Keep multiple payment options.",

    "📍 Share your itinerary with family.",

    "🎫 Book attractions in advance."

]

day = datetime.now().day

st.info(tips[day % len(tips)])

st.divider()

# ---------------------------------
# Emergency Contacts
# ---------------------------------

st.subheader("☎ Travel Essentials")

left, right = st.columns(2)

with left:

    st.success("""
🚑 Emergency Number

112

🌍 International Assistance
""")

with right:

    st.success("""
🛂 Keep digital copies of

• Passport

• Visa

• Tickets

• Insurance
""")

st.divider()

st.caption("Made with ❤️ by TripGenie AI")