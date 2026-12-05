import streamlit as st
from style import apply_custom_sidebar_style

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="EcoPantry - Home",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_sidebar_style()

# =========================================================
# CSS STYLING
# =========================================================

st.markdown("""
<style>
.stApp {
    background: radial-gradient(circle at 50% 0%, rgba(0, 255, 135, 0.07) 0%, rgba(14, 19, 17, 1) 50%), #0E1311;
}

.block-container {
    padding-top: 2.5rem !important;
    padding-bottom: 4rem !important;
    max-width: 1050px;
}

.hero-container {
    background: linear-gradient(135deg, rgba(20, 32, 26, 0.85) 0%, rgba(12, 20, 16, 0.95) 100%);
    border: 1px solid rgba(0, 255, 135, 0.25);
    border-radius: 24px;
    padding: 3rem 2.5rem;
    text-align: center;
    margin-bottom: 2.5rem;
    backdrop-filter: blur(16px);
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.5);
}

.page-title {
    background: linear-gradient(
        135deg,
        #A8E6CF 0%,
        #00FF87 50%,
        #2E7D32 100%
    );
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
    font-size: 3rem;
    letter-spacing: -0.5px;
    margin-bottom: 0.8rem;
    filter: drop-shadow(0 0 15px rgba(0,255,135,0.3));
}

.page-subtitle {
    color: #8E9B90;
    font-size: 1.15rem;
    max-width: 650px;
    margin: 0 auto;
    line-height: 1.6;
}

.feature-card {
    background: linear-gradient(145deg, rgba(22, 28, 25, 0.9) 0%, rgba(15, 20, 18, 0.95) 100%);
    border: 1px solid rgba(0,255,135,0.18);
    border-radius: 20px;
    padding: 1.8rem;
    height: 100%;
    box-shadow: 0 10px 30px rgba(0,0,0,0.45);
    backdrop-filter: blur(14px);
    transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.feature-card:hover {
    border-color: rgba(0,255,135,0.45);
    transform: translateY(-4px);
    box-shadow: 0 14px 35px rgba(0,255,135,0.12), 0 10px 30px rgba(0,0,0,0.5);
}

.card-title {
    color: #00FF87;
    font-size: 1.25rem;
    font-weight: 700;
    margin-bottom: 0.8rem;
    text-shadow: 0 0 8px rgba(0,255,135,0.25);
}

.card-text {
    color: #C0C0C0;
    font-size: 0.95rem;
    line-height: 1.6;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero-container">
    <h1 class="page-title">🌿 Welcome to EcoPantry</h1>
    <p class="page-subtitle">
        Your intelligent, AI-powered kitchen companion designed to eliminate household food waste, 
        optimize grocery spending, and champion sustainable living.
    </p>
</div>
""", unsafe_allow_html=True)

# =========================================================
# FEATURE GRID
# =========================================================

col1, col2, col3 = st.columns(3, gap="medium")

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">📦 Smart Pantry Ledger</div>
        <div class="card-text">
            Track your stocked items, monitor expiration countdowns in real-time, and get automated email alerts before food spoils.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">📷 AI Vision Scanner</div>
        <div class="card-text">
            Instantly decode package barcodes via OpenFoodFacts and extract expiration dates using robust OCR computer vision.
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="card-title">🍳 Zero-Waste Recipes</div>
        <div class="card-text">
            Match available pantry ingredients and leftovers with our intelligent engine to generate delicious zero-waste meals.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# Callout banner for sidebar navigation
st.info("👈 **Get Started:** Use the sidebar menu to navigate between your Pantry Inventory, AI Scanner, Recipe Engine, Waste Auditor, and Analytics dashboards!")

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="text-align: center; color: #6C7A70; font-size: 0.88rem; margin-top: 1rem;">
    <strong style="color:#00FF87;">EcoPantry</strong> — Reducing Food Waste Since 2026
    <br>
    <span style="opacity: 0.8;">Made with Python • Streamlit • Pandas • AI</span>
</div>
""", unsafe_allow_html=True)
