import os
import base64
import random
from datetime import date, datetime
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from style import apply_custom_sidebar_style

# --- Page Config (Declared Once) ---
st.set_page_config(
    page_title="EcoPantry - Home",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_custom_sidebar_style()

# --- Define Navigation Pages ---
# This explicitly renames your files in the sidebar and assigns clean icons!
pg = st.navigation([
    st.Page("pages/1_Home.py", title="Home", icon="🌿", default=True),
    st.Page("pages/2_Pantry.py", title="Pantry", icon="📋"),
    st.Page("pages/3_Leftovers.py", title="Leftovers", icon="🍽️"),
    st.Page("pages/4_Chatbot.py", title="Chatbot", icon="🤖"),
    st.Page("pages/5_About.py", title="About", icon="ℹ️"),
    st.Page("pages/analytics.py", title="Analytics", icon="📊"),
    st.Page("pages/recipe.py", title="Recipe", icon="📖"),
    st.Page("pages/scanner.py", title="Scanner", icon="📷"),
    st.Page("pages/8_Waste_Auditor.py", title="Waste Auditor", icon="🍽️")
])

# --- Run Navigation Router ---
pg.run()
# --- Helper Functions ---
def get_image_base64(path):
    try:
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    except Exception:
        return None

logo_b64 = get_image_base64("assets/logo.png")

# --- Data Processing for Dynamic Metrics ---
pantry_path = "data/pantry.csv"
leftovers_path = "data/leftovers.csv"

pantry_df = pd.read_csv(pantry_path) if os.path.exists(pantry_path) else pd.DataFrame(columns=["Product", "Category", "Expiry Date", "Quantity"])
leftovers_df = pd.read_csv(leftovers_path) if os.path.exists(leftovers_path) else pd.DataFrame(columns=["Item", "Days Stored"])

today = date.today()

total_pantry = len(pantry_df)
total_leftovers = len(leftovers_df)

expiring_soon_count = 0
expired_count = 0
fresh_count = 0
alerts = []
rec_message = "Your inventory looks good! Keep tracking items to minimize household food waste."

# Track status per row for interactive search filtering
statuses = []

if not pantry_df.empty and "Expiry Date" in pantry_df.columns:
    for idx, row in pantry_df.iterrows():
        try:
            exp_date = datetime.strptime(str(row["Expiry Date"]).strip(), "%Y-%m-%d").date()
            diff = (exp_date - today).days

            if diff < 0:
                expired_count += 1
                statuses.append("Expired")
                alerts.append(f"❌ <strong>{row['Product']}</strong> expired {abs(diff)} day(s) ago!")
            elif diff <= 2:
                expiring_soon_count += 1
                statuses.append("Expiring Soon")
                msg = f"⏱️ <strong>{row['Product']}</strong> expires today!" if diff == 0 else f"⚠️ <strong>{row['Product']}</strong> expires in {diff} day(s)!"
                alerts.append(msg)
                rec_message = f"💡 <strong>{row['Product']}</strong> is expiring soon! Consider cooking a recipe using it today."
            else:
                fresh_count += 1
                statuses.append("Fresh")
        except Exception:
            statuses.append("Unknown")
    pantry_df["Status"] = statuses

# Eco Score & SVG Ring Calculation
overdue_leftovers = len(leftovers_df[leftovers_df["Days Stored"] > 3]) if not leftovers_df.empty and "Days Stored" in leftovers_df.columns else 0
raw_score = 100 - (expired_count * 5) - (overdue_leftovers * 2) + (fresh_count * 1)
eco_score = max(0, min(100, raw_score))

circumference = 175.9
stroke_offset = circumference - (eco_score / 100) * circumference

# --- Next-Gen Clean Glassmorphic UI Styling ---
st.markdown("""
    <style>
    hr {
        display: none !important;
    }

    /* Ambient Aurora Background */
    .stApp {
        background: radial-gradient(circle at 50% 0%, rgba(0, 255, 135, 0.08) 0%, rgba(11, 15, 13, 1) 48%), #0B0F0D;
    }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
        max-width: 1100px;
    }

    /* Entrance Keyframes */
    @keyframes fadeSlideUp {
        0% { opacity: 0; transform: translateY(18px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 12px 35px rgba(0, 0, 0, 0.6), 0 0 25px rgba(0, 255, 135, 0.25); }
        50% { box-shadow: 0 12px 40px rgba(0, 0, 0, 0.7), 0 0 42px rgba(0, 255, 135, 0.45); }
    }

    .fade-in-1 { animation: fadeSlideUp 0.6s ease-out forwards; }
    .fade-in-2 { animation: fadeSlideUp 0.8s ease-out forwards; }
    .fade-in-3 { animation: fadeSlideUp 1.0s ease-out forwards; }

    /* Clean Sidebar Customization */
    section[data-testid="stSidebar"] {
        background-color: #101412 !important;
        border-right: 1px solid rgba(0, 255, 135, 0.12);
    }

    div[data-testid="stSidebarNav"] ul {
        padding-top: 1rem;
    }

    div[data-testid="stSidebarNav"] li a {
        border-radius: 12px !important;
        margin: 4px 10px !important;
        padding: 10px 16px !important;
        transition: all 0.3s ease !important;
        color: #9EAB9C !important;
        font-weight: 500 !important;
    }

    div[data-testid="stSidebarNav"] li a:hover {
        background: rgba(0, 255, 135, 0.08) !important;
        color: #00FF87 !important;
        transform: translateX(4px);
    }

    div[data-testid="stSidebarNav"] li a[aria-selected="true"] {
        background: linear-gradient(90deg, rgba(0, 255, 135, 0.2) 0%, rgba(0, 255, 135, 0.02) 100%) !important;
        border-left: 3px solid #00FF87 !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
    }

    /* Hero Typography */
    .hero-title {
        text-align: center;
        font-size: 3.7rem !important;
        font-weight: 900;
        background: linear-gradient(135deg, #E8F5E9 0%, #00FF87 50%, #1B5E20 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1.2px;
        margin-bottom: 0.3rem;
        filter: drop-shadow(0 0 28px rgba(0, 255, 135, 0.35));
    }
    
    .hero-subtitle {
        text-align: center;
        font-size: 1.15rem !important;
        font-weight: 400;
        color: #9AA89D !important;
        margin-bottom: 1.8rem;
        letter-spacing: 0.3px;
    }

    /* Glowing Logo Ring */
    .logo-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 0.5rem 0 2.4rem 0;
    }

    .logo-wrapper {
        padding: 8px;
        border-radius: 28px;
        background: linear-gradient(135deg, rgba(0, 255, 135, 0.35), rgba(0, 255, 135, 0.05));
        animation: pulseGlow 4s infinite ease-in-out;
        transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .logo-wrapper:hover {
        transform: scale(1.05) rotate(1deg);
    }

    .logo-wrapper img {
        max-width: 190px;
        width: 100%;
        border-radius: 20px;
        display: block;
    }

    /* Metric Dashboard Grid */
    .stats-banner {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1.2rem;
        margin-bottom: 2rem;
    }

    .stat-card {
        background: linear-gradient(180deg, rgba(24, 32, 28, 0.85) 0%, rgba(16, 21, 18, 0.9) 100%);
        border: 1px solid rgba(0, 255, 135, 0.16);
        border-radius: 20px;
        padding: 1.3rem 1rem;
        text-align: center;
        backdrop-filter: blur(16px);
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
        transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }

    .stat-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 3px;
        background: linear-gradient(90deg, transparent, #00FF87, transparent);
        opacity: 0.8;
    }

    .stat-card:hover {
        border-color: rgba(0, 255, 135, 0.5);
        transform: translateY(-5px);
        box-shadow: 0 14px 35px rgba(0, 255, 135, 0.18);
    }

    .stat-number {
        font-size: 2.3rem;
        font-weight: 800;
        color: #00FF87;
        text-shadow: 0 0 15px rgba(0, 255, 135, 0.35);
        line-height: 1.1;
    }

    .stat-label {
        font-size: 0.8rem;
        color: #8E9B90;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.9px;
        margin-top: 0.45rem;
    }

    /* Alert & Rec Banners */
    .alert-box {
        background: linear-gradient(135deg, rgba(255, 75, 75, 0.1) 0%, rgba(25, 15, 15, 0.8) 100%);
        border: 1px solid rgba(255, 75, 75, 0.35);
        border-left: 5px solid #FF5252;
        border-radius: 16px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1.8rem;
        backdrop-filter: blur(12px);
        box-shadow: 0 8px 24px rgba(255, 75, 75, 0.1);
    }
    
    .alert-item {
        color: #FF9E9E;
        font-size: 0.95rem;
        margin-bottom: 0.4rem;
    }

    .rec-box {
        background: linear-gradient(135deg, rgba(0, 255, 135, 0.08) 0%, rgba(18, 25, 21, 0.85) 100%);
        border: 1px solid rgba(0, 255, 135, 0.25);
        border-left: 5px solid #00FF87;
        border-radius: 16px;
        padding: 1.3rem 1.6rem;
        margin-bottom: 2.2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
        backdrop-filter: blur(12px);
    }

    .section-title {
        color: #E8F0EA;
        font-size: 1.35rem;
        font-weight: 700;
        margin-top: 1.2rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 8px;
        letter-spacing: 0.2px;
    }

    /* Action Buttons Styling */
    div.stButton > button {
        background: rgba(20, 26, 23, 0.85) !important;
        border: 1px solid rgba(0, 255, 135, 0.25) !important;
        color: #00FF87 !important;
        border-radius: 14px !important;
        font-weight: 700 !important;
        font-size: 0.84rem !important;
        height: 3.4rem !important;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
        width: 100%;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #00FF87 0%, #1B5E20 100%) !important;
        color: #060A08 !important;
        border-color: #00FF87 !important;
        box-shadow: 0 0 25px rgba(0, 255, 135, 0.5) !important;
        transform: translateY(-3px);
    }

    /* Feature Grid with Shimmer Sweep */
    .grid-container {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 1.3rem;
        margin-top: 1rem;
        margin-bottom: 2.5rem;
    }

    .feature-card {
        background: linear-gradient(145deg, rgba(22, 29, 25, 0.8) 0%, rgba(15, 20, 17, 0.9) 100%);
        border: 1px solid rgba(0, 255, 135, 0.16);
        border-radius: 20px;
        padding: 1.7rem;
        backdrop-filter: blur(14px);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }

    .feature-card::after {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 60%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(0, 255, 135, 0.08), transparent);
        transform: skewX(-25deg);
        transition: left 0.65s ease;
    }

    .feature-card:hover::after {
        left: 150%;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        border-color: rgba(0, 255, 135, 0.45);
        box-shadow: 0 12px 32px rgba(0, 255, 135, 0.14);
    }

    .feature-icon { font-size: 2.2rem; margin-bottom: 0.8rem; }
    .feature-title { color: #00FF87; font-size: 1.15rem; font-weight: 700; margin-bottom: 0.45rem; }
    .feature-desc { color: #B0BEC5; font-size: 0.92rem; line-height: 1.6; }
    </style>
""", unsafe_allow_html=True)

# --- Hero Section ---
st.markdown("<div class='fade-in-1'>", unsafe_allow_html=True)
st.markdown("<h1 class='hero-title'>🌿 EcoPantry</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>AI-Powered Smart Food Waste Management & Pantry Tracker</p>", unsafe_allow_html=True)

# --- Logo Display ---
if logo_b64:
    st.markdown(
        f"""
        <div class="logo-container">
            <div class="logo-wrapper">
                <img src="data:image/png;base64,{logo_b64}" alt="EcoPantry Logo">
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )
st.markdown("</div>", unsafe_allow_html=True)

# --- Dynamic Metrics Banner with Animated SVG Eco-Score Gauge ---
st.markdown(f"""
<div class="stats-banner fade-in-2">
    <div class="stat-card">
        <div class="stat-number">{total_pantry}</div>
        <div class="stat-label">Pantry Items</div>
    </div>
    <div class="stat-card">
        <div class="stat-number" style="color: #FFB74D; text-shadow: 0 0 15px rgba(255, 183, 77, 0.35);">{expiring_soon_count}</div>
        <div class="stat-label">Expiring Soon</div>
    </div>
    <div class="stat-card">
        <div class="stat-number" style="color: #64B5F6; text-shadow: 0 0 15px rgba(100, 181, 246, 0.35);">{total_leftovers}</div>
        <div class="stat-label">Leftovers</div>
    </div>
    <div class="stat-card">
        <div style="position: relative; width: 68px; height: 68px; display: flex; align-items: center; justify-content: center;">
            <svg width="68" height="68" style="transform: rotate(-90deg);">
                <circle cx="34" cy="34" r="28" stroke="rgba(0, 255, 135, 0.15)" stroke-width="6" fill="transparent" />
                <circle cx="34" cy="34" r="28" stroke="#00FF87" stroke-width="6" fill="transparent"
                        stroke-dasharray="{circumference}" stroke-dashoffset="{stroke_offset}" stroke-linecap="round" />
            </svg>
            <span style="position: absolute; font-size: 1.05rem; font-weight: 800; color: #00FF87;">{eco_score}%</span>
        </div>
        <div class="stat-label" style="margin-top: 0.25rem;">Eco Score</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Tip of the Day ---
tips = [
    "🍌 Store bananas away from other fruits to prevent them from ripening too fast.",
    "🌿 Freeze fresh herbs in olive oil using ice cube trays for easy cooking portioning.",
    "🥔 Keep potatoes away from onions; ethylene gas from onions causes potatoes to sprout.",
    "🍞 Store bread in the freezer instead of the fridge to prevent it from going stale.",
    "🥬 Wrap leafy greens in paper towels before refrigerating to absorb excess moisture."
]
st.info(f"💡 **Tip of the Day:** {random.choice(tips)}")

# --- Smart Alerts ---
if alerts:
    st.markdown('<div class="alert-box"><h4 style="color:#FF6B6B; margin:0 0 8px 0; font-weight:700;">🔔 Today\'s Urgent Alerts</h4>' + "".join([f'<div class="alert-item">{a}</div>' for a in alerts]) + '</div>', unsafe_allow_html=True)

# --- AI Recommendation Box ---
st.markdown(f"""
    <div class="rec-box fade-in-3">
        <h4 style="color: #00FF87; margin:0 0 6px 0; font-weight: 700; font-size: 1.05rem;">🤖 AI Insights & Recommendations</h4>
        <p style="color: #E0E0E0; margin:0; font-size: 0.95rem; line-height: 1.5;">{rec_message}</p>
    </div>
""", unsafe_allow_html=True)

# --- Quick Navigation Buttons ---
st.markdown("<div class='section-title'>⚡ Quick Dashboard Navigation</div>", unsafe_allow_html=True)

b2, b3, b4, b5, b6, b7, b8, b9 = st.columns(8)

def safe_navigate(possible_paths):
    if isinstance(possible_paths, str):
        possible_paths = [possible_paths]
    for path in possible_paths:
        try:
            st.switch_page(path)
            return
        except Exception:
            continue
    st.error(f"Could not open page. Please check your `pages/` directory.")

if b2.button("📋 Pantry", key="btn_pantry"): safe_navigate(["pages/2_Pantry.py", "pages/Pantry.py"])
if b3.button("🍽️ Leftovers", key="btn_leftovers"): safe_navigate(["pages/3_Leftovers.py", "pages/Leftovers.py"])
if b4.button("🤖 Assistant", key="btn_chatbot"): safe_navigate(["pages/4_Chatbot.py", "pages/Chatbot.py"])
if b5.button("ℹ️ About", key="btn_about"): safe_navigate(["pages/5_About.py", "pages/About.py"])
if b6.button("📊 Analytics", key="btn_analytics"): safe_navigate(["pages/analytics.py", "pages/Analytics.py"])
if b7.button("📖 Recipes", key="btn_recipes"): safe_navigate(["pages/recipe.py", "pages/6_Recipe.py", "pages/Recipe.py"])
if b8.button("📷 Scanner", key="btn_scanner"): safe_navigate(["pages/scanner.py", "pages/Scanner.py"])
if b9.button("🍽️ Auditor", key="btn_waste_auditor"): safe_navigate(["pages/8_Waste_Auditor.py", "pages/Waste_Auditor.py"])

st.write("")

# --- Interactive Global Inventory Search & Status Filter ---
search_col, filter_col = st.columns([2.2, 1])
with search_col:
    search_query = st.text_input("🔍 Quick Inventory Search...", placeholder="Type product or ingredient name (e.g., Milk, Eggs, Rice)...")
with filter_col:
    status_filter = st.selectbox("Filter by Freshness", ["All Items", "Fresh", "Expiring Soon", "Expired"])

if search_query or status_filter != "All Items":
    filtered_pantry = pantry_df.copy()
    if not filtered_pantry.empty:
        if search_query:
            filtered_pantry = filtered_pantry[filtered_pantry["Product"].str.contains(search_query, case=False, na=False)]
        if status_filter != "All Items" and "Status" in filtered_pantry.columns:
            filtered_pantry = filtered_pantry[filtered_pantry["Status"] == status_filter]
            
    st.markdown("### 🔎 Matching Inventory")
    if not filtered_pantry.empty:
        st.dataframe(filtered_pantry, use_container_width=True, hide_index=True)
    else:
        st.caption("No matching items found in your active pantry.")
    st.write("")

# --- Feature Capabilities Grid ---
st.markdown("<div class='section-title'>🚀 Core System Capabilities</div>", unsafe_allow_html=True)
st.markdown("""
<div class="grid-container">
    <div class="feature-card">
        <div class="feature-icon">📦</div>
        <div class="feature-title">Smart Item Logger</div>
        <div class="feature-desc">Instantly log packaged and fresh groceries with automated expiration date calculators and storage tags.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">📋</div>
        <div class="feature-title">Live Inventory Monitor</div>
        <div class="feature-desc">Keep active track of shelf life with color-coded freshness badges, sorting filters, and expiry countdowns.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🍽️</div>
        <div class="feature-title">Leftover Auto-Manager</div>
        <div class="feature-desc">Smart tracking algorithms highlight safe refrigerator storage durations for cooked food to prevent waste.</div>
    </div>
    <div class="feature-card">
        <div class="feature-icon">🤖</div>
        <div class="feature-title">EcoPantry AI Copilot</div>
        <div class="feature-desc">Chat directly with our integrated AI assistant to craft custom recipes using ingredients expiring soon in your pantry.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# --- Floating Glowing Assistant Drawer Injection ---
def render_floating_bot():
    bot_code = """
    <script>
    (function() {
        if (window.parent.document.getElementById('ecopantry-chat-widget')) return;

        const container = window.parent.document.createElement('div');
        container.id = 'ecopantry-chat-widget';
        container.style.cssText = `
            position: fixed; bottom: 25px; right: 25px; z-index: 999999;
            display: flex; flex-direction: column; align-items: flex-end; gap: 12px;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        `;

        const modal = window.parent.document.createElement('div');
        modal.id = 'ecopantry-chat-modal';
        modal.style.cssText = `
            display: none; width: 380px; height: 580px; background: #1A1F1C;
            border: 1px solid rgba(0, 255, 135, 0.4); border-radius: 20px;
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.7), 0 0 20px rgba(0, 255, 135, 0.2);
            overflow: hidden; transition: all 0.3s ease;
        `;
        modal.innerHTML = `
            <iframe src="https://www.chatbase.co/chatbot-iframe/voXMr1BILlDLuXX4wRTSy" width="100%" height="100%" frameborder="0" allow="microphone"></iframe>
        `;

        const botBar = window.parent.document.createElement('div');
        botBar.style.cssText = `display: flex; align-items: center; gap: 12px;`;

        const tooltip = window.parent.document.createElement('div');
        tooltip.id = 'ecopantry-chat-tooltip';
        tooltip.innerHTML = "Hi! I'm your EcoPantry assistant 👋";
        tooltip.style.cssText = `
            background: rgba(26, 31, 28, 0.95); color: #E0E0E0; border: 1px solid rgba(0, 255, 135, 0.3);
            padding: 10px 18px; border-radius: 20px; font-size: 0.88rem; font-weight: 600;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4); backdrop-filter: blur(8px); white-space: nowrap;
        `;

        const btn = window.parent.document.createElement('button');
        btn.innerHTML = `
            <svg id="bot-svg-icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#00FF87" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path>
                <path d="M12 8l1 2 2 1-2 1-1 2-1-2-2-1 2-1z"></path>
            </svg>
        `;
        btn.style.cssText = `
            background: #121614; border: 1px solid rgba(0, 255, 135, 0.4); width: 56px; height: 56px;
            border-radius: 50%; display: flex; align-items: center; justify-content: center; cursor: pointer;
            box-shadow: 0 8px 20px rgba(0,0,0,0.5), 0 0 10px rgba(0, 255, 135, 0.2); transition: all 0.35s ease;
        `;

        btn.onmouseover = () => { 
            btn.style.transform = 'scale(1.12)';
            btn.style.boxShadow = '0 0 25px rgba(0, 255, 135, 0.7), 0 8px 20px rgba(0,0,0,0.6)';
        };
        btn.onmouseout = () => { 
            btn.style.transform = 'scale(1)';
            btn.style.boxShadow = '0 8px 20px rgba(0,0,0,0.5), 0 0 10px rgba(0, 255, 135, 0.2)';
        };

        let isOpen = false;
        btn.onclick = () => {
            isOpen = !isOpen;
            modal.style.display = isOpen ? 'block' : 'none';
            tooltip.style.display = isOpen ? 'none' : 'block';
        };

        botBar.appendChild(tooltip);
        botBar.appendChild(btn);
        container.appendChild(modal);
        container.appendChild(botBar);
        window.parent.document.body.appendChild(container);
    })();
    </script>
    """
    components.html(bot_code, height=0, width=0)

render_floating_bot()

# --- Footer Section ---
st.markdown("""
    <div style="
        text-align: center; width: 100%; margin-top: 3rem; padding-top: 1.8rem; padding-bottom: 2rem;
        border-top: 1px solid rgba(255, 255, 255, 0.08); color: #6C7A70; font-size: 0.88rem; line-height: 1.6;
    ">
        <strong style="color: #00FF87;">EcoPantry</strong> — Reducing Household Food Waste Since 2026<br>
        <span style="opacity: 0.8;">Made with Python • Streamlit • Pandas • AI</span>
    </div>
""", unsafe_allow_html=True)
