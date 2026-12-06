import os
import base64
import random
from datetime import date, datetime
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from style import apply_custom_sidebar_style

apply_custom_sidebar_style()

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

overdue_leftovers = len(leftovers_df[leftovers_df["Days Stored"] > 3]) if not leftovers_df.empty and "Days Stored" in leftovers_df.columns else 0
raw_score = 100 - (expired_count * 5) - (overdue_leftovers * 2) + (fresh_count * 1)
eco_score = max(0, min(100, raw_score))

circumference = 175.9
stroke_offset = circumference - (eco_score / 100) * circumference

# --- Hero Section ---
st.markdown("<div class='fade-in-1'>", unsafe_allow_html=True)
st.markdown("<h1 class='hero-title'>🌿 EcoPantry</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-subtitle'>AI-Powered Smart Food Waste Management & Pantry Tracker</p>", unsafe_allow_html=True)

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

# --- Dynamic Metrics Banner ---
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

# --- Tip of the Day & Alerts ---
tips = [
    "🍌 Store bananas away from other fruits to prevent them from ripening too fast.",
    "🌿 Freeze fresh herbs in olive oil using ice cube trays for easy cooking portioning.",
    "🥔 Keep potatoes away from onions; ethylene gas from onions causes potatoes to sprout.",
    "🍞 Store bread in the freezer instead of the fridge to prevent it from going stale.",
    "🥬 Wrap leafy greens in paper towels before refrigerating to absorb excess moisture."
]
st.info(f"💡 **Tip of the Day:** {random.choice(tips)}")

if alerts:
    st.markdown('<div class="alert-box"><h4 style="color:#FF6B6B; margin:0 0 8px 0; font-weight:700;">🔔 Today\'s Urgent Alerts</h4>' + "".join([f'<div class="alert-item">{a}</div>' for a in alerts]) + '</div>', unsafe_allow_html=True)

st.markdown(f"""
    <div class="rec-box fade-in-3">
        <h4 style="color: #00FF87; margin:0 0 6px 0; font-weight: 700; font-size: 1.05rem;">🤖 AI Insights & Recommendations</h4>
        <p style="color: #E0E0E0; margin:0; font-size: 0.95rem; line-height: 1.5;">{rec_message}</p>
    </div>
""", unsafe_allow_html=True)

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
