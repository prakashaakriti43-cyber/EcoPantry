import streamlit as st
from style import apply_custom_sidebar_style

# --- Page Config ---
st.set_page_config(
    page_title="EcoPantry - Home",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_sidebar_style()

# --- Define Navigation Router ---
pg = st.navigation([
    st.Page("pages/0_Home.py", title="Home", icon="🌿", default=True),
    st.Page("pages/2_Pantry.py", title="Pantry", icon="📋"),
    st.Page("pages/3_Leftovers.py", title="Leftovers", icon="🍽️"),
    st.Page("pages/4_Scanner.py", title="Scanner", icon="📷"),
    st.Page("pages/5_Recipe.py", title="Recipe", icon="📖"),
    st.Page("pages/6_Analytics.py", title="Analytics", icon="📊"),
    st.Page("pages/7_Chatbot.py", title="Chatbot", icon="🤖"),
    st.Page("pages/8_Waste_Auditor.py", title="Waste Auditor", icon="🍽️"),
    st.Page("pages/1_About.py", title="About", icon="ℹ️"),
])

# --- Run Router ---
pg.run()
