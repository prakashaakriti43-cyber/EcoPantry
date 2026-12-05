import os
import pandas as pd
import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="EcoPantry - Pantry Manager",
    page_icon="📋",
    layout="wide"
)

# --- Matching Global Glassmorphic Styling ---
st.markdown("""
    <style>
    hr { display: none !important; }
    
    .stApp {
        background: radial-gradient(circle at 50% 0%, rgba(0, 255, 135, 0.08) 0%, rgba(11, 15, 13, 1) 48%), #0B0F0D;
    }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
        max-width: 1100px;
    }

    /* Sidebar Customization */
    section[data-testid="stSidebar"] {
        background-color: #101412 !important;
        border-right: 1px solid rgba(0, 255, 135, 0.12);
    }

    /* Sub-Page Title Styling */
    .sub-hero-title {
        font-size: 2.5rem !important;
        font-weight: 800;
        background: linear-gradient(135deg, #E8F5E9 0%, #00FF87 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.3rem;
    }
    
    .sub-hero-subtitle {
        color: #9AA89D !important;
        font-size: 1.05rem;
        margin-bottom: 2rem;
    }

    /* Custom Buttons */
    div.stButton > button {
        background: rgba(20, 26, 23, 0.85) !important;
        border: 1px solid rgba(0, 255, 135, 0.25) !important;
        color: #00FF87 !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        transition: all 0.3s ease !important;
        width: 100%;
        backdrop-filter: blur(10px);
    }
    div.stButton > button:hover {
        background: linear-gradient(135deg, #00FF87 0%, #1B5E20) !important;
        color: #060A08 !important;
        border-color: #00FF87 !important;
        box-shadow: 0 0 20px rgba(0, 255, 135, 0.4) !important;
        transform: translateY(-2px);
    }
    </style>
""", unsafe_allow_html=True)

# --- Navigation Link Back ---
if st.button("← Back to Home Dashboard"):
    st.switch_page("app.py")

st.markdown("<h1 class='sub-hero-title'>📋 Pantry Inventory Manager</h1>", unsafe_allow_html=True)
st.markdown("<p class='sub-hero-subtitle'>Active tracking, expiration monitoring, and instant stock management.</p>", unsafe_allow_html=True)

# --- Load Data Safely ---
pantry_path = "data/pantry.csv"
if os.path.exists(pantry_path):
    df = pd.read_csv(pantry_path)
else:
    df = pd.DataFrame(columns=["Product", "Category", "Expiry Date", "Quantity"])

# --- Main Sub-Page Content ---
if not df.empty:
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("Your pantry is currently empty. Use your smart logger or home page demo mode to populate items.")
