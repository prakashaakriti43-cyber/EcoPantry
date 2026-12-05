import os
import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="EcoPantry - About",
    page_icon="ℹ️",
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
        max-width: 1000px;
    }

    /* Sidebar Customization */
    section[data-testid="stSidebar"] {
        background-color: #101412 !important;
        border-right: 1px solid rgba(0, 255, 135, 0.12);
    }

    /* Hero Typography */
    .hero-title {
        font-size: 2.8rem !important;
        font-weight: 800;
        background: linear-gradient(135deg, #E8F5E9 0%, #00FF87 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.4rem;
    }
    
    .hero-subtitle {
        color: #9AA89D !important;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
    }

    /* About Cards */
    .about-card {
        background: linear-gradient(145deg, rgba(22, 29, 25, 0.8) 0%, rgba(15, 20, 17, 0.9) 100%);
        border: 1px solid rgba(0, 255, 135, 0.16);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(14px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    .about-card h3 {
        color: #00FF87;
        margin-top: 0;
        font-size: 1.35rem;
        font-weight: 700;
    }

    .about-card p {
        color: #B0BEC5;
        line-height: 1.6;
        font-size: 0.98rem;
        margin-bottom: 0;
    }

    /* Custom Back Button */
    div.stButton > button {
        background: rgba(20, 26, 23, 0.85) !important;
        border: 1px solid rgba(0, 255, 135, 0.25) !important;
        color: #00FF87 !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        transition: all 0.3s ease !important;
        height: 3.2rem;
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

# --- Back to Home Button ---
if st.button("← Back to Home Dashboard"):
    st.switch_page("app.py")

# --- Header Section ---
st.markdown("<h1 class='hero-title'>ℹ️ About EcoPantry</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>Empowering sustainable kitchens and eliminating household food waste through artificial intelligence.</p>", unsafe_allow_html=True)

# --- Content Cards ---
st.markdown("""
<div class="about-card">
    <h3>🌍 Our Mission</h3>
    <p>Household food waste is a massive contributor to global carbon emissions and economic loss. EcoPantry was built to solve this at the root by giving households intelligent, real-time visibility over their pantry inventory, automated expiration alerts, and AI-driven recipe generation that turns soon-to-expire ingredients into delicious meals.</p>
</div>

<div class="about-card">
    <h3>✨ Core Features</h3>
    <p>• <strong>Smart Expiry Tracker:</strong> Automatically flags items approaching their expiration date.<br>
    • <strong>Leftover Auto-Manager:</strong> Keeps track of cooked food safety limits.<br>
    • <strong>AI Copilot & Recipes:</strong> Instantly suggests custom dishes based on what you already have.<br>
    • <strong>Eco Score Tracking:</strong> Gamifies your sustainability journey with real-time impact metrics.</p>
</div>

<div class="about-card">
    <h3>🛠️ Built With</h3>
    <p>EcoPantry is engineered using <strong>Python</strong>, <strong>Streamlit</strong>, <strong>Pandas</strong>, <strong>Plotly</strong>, and advanced AI integration to deliver a lightning-fast, glassmorphic user experience.</p>
</div>
""", unsafe_allow_html=True)import os
import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="EcoPantry - About",
    page_icon="ℹ️",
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
        max-width: 1000px;
    }

    /* Sidebar Customization */
    section[data-testid="stSidebar"] {
        background-color: #101412 !important;
        border-right: 1px solid rgba(0, 255, 135, 0.12);
    }

    /* Hero Typography */
    .hero-title {
        font-size: 2.8rem !important;
        font-weight: 800;
        background: linear-gradient(135deg, #E8F5E9 0%, #00FF87 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.4rem;
    }
    
    .hero-subtitle {
        color: #9AA89D !important;
        font-size: 1.1rem;
        margin-bottom: 2.5rem;
    }

    /* About Cards */
    .about-card {
        background: linear-gradient(145deg, rgba(22, 29, 25, 0.8) 0%, rgba(15, 20, 17, 0.9) 100%);
        border: 1px solid rgba(0, 255, 135, 0.16);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(14px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
    }

    .about-card h3 {
        color: #00FF87;
        margin-top: 0;
        font-size: 1.35rem;
        font-weight: 700;
    }

    .about-card p {
        color: #B0BEC5;
        line-height: 1.6;
        font-size: 0.98rem;
        margin-bottom: 0;
    }

    /* Custom Back Button */
    div.stButton > button {
        background: rgba(20, 26, 23, 0.85) !important;
        border: 1px solid rgba(0, 255, 135, 0.25) !important;
        color: #00FF87 !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        transition: all 0.3s ease !important;
        height: 3.2rem;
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

# --- Back to Home Button ---
if st.button("← Back to Home Dashboard"):
    st.switch_page("app.py")

# --- Header Section ---
st.markdown("<h1 class='hero-title'>ℹ️ About EcoPantry</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>Empowering sustainable kitchens and eliminating household food waste through artificial intelligence.</p>", unsafe_allow_html=True)

# --- Content Cards ---
st.markdown("""
<div class="about-card">
    <h3>🌍 Our Mission</h3>
    <p>Household food waste is a massive contributor to global carbon emissions and economic loss. EcoPantry was built to solve this at the root by giving households intelligent, real-time visibility over their pantry inventory, automated expiration alerts, and AI-driven recipe generation that turns soon-to-expire ingredients into delicious meals.</p>
</div>

<div class="about-card">
    <h3>✨ Core Features</h3>
    <p>• <strong>Smart Expiry Tracker:</strong> Automatically flags items approaching their expiration date.<br>
    • <strong>Leftover Auto-Manager:</strong> Keeps track of cooked food safety limits.<br>
    • <strong>AI Copilot & Recipes:</strong> Instantly suggests custom dishes based on what you already have.<br>
    • <strong>Eco Score Tracking:</strong> Gamifies your sustainability journey with real-time impact metrics.</p>
</div>

<div class="about-card">
    <h3>🛠️ Built With</h3>
    <p>EcoPantry is engineered using <strong>Python</strong>, <strong>Streamlit</strong>, <strong>Pandas</strong>, <strong>Plotly</strong>, and advanced AI integration to deliver a lightning-fast, glassmorphic user experience.</p>
</div>
""", unsafe_allow_html=True)
