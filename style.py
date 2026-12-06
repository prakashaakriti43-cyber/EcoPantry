import streamlit as st

def apply_custom_sidebar_style():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    section[data-testid="stSidebar"] {
        background-color: #0E1311 !important;
        border-right: 1px solid rgba(0, 255, 135, 0.12) !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    div[data-testid="stSidebarNav"] ul {
        padding-top: 1rem;
    }

    section[data-testid="stSidebar"] ul li a {
        border-radius: 12px !important;
        margin: 4px 10px !important;
        padding: 11px 16px !important;
        color: #8E9B90 !important;
        font-weight: 500 !important;
        font-size: 0.95rem !important;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275) !important;
    }

    section[data-testid="stSidebar"] ul li a:hover {
        background: rgba(0, 255, 135, 0.08) !important;
        color: #00FF87 !important;
        transform: translateX(4px);
    }

    section[data-testid="stSidebar"] ul li a[aria-selected="true"] {
        background: linear-gradient(90deg, rgba(0, 255, 135, 0.18) 0%, rgba(0, 255, 135, 0.03) 100%) !important;
        color: #FFFFFF !important;
        font-weight: 700 !important;
        border-left: 3px solid #00FF87 !important;
        border-radius: 4px 12px 12px 4px !important;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4), inset 0 0 10px rgba(0, 255, 135, 0.05) !important;
    }

    /* Automatically rename first sidebar link ("app") to "Home" */
    div[data-testid="stSidebarNav"] li:first-child a span {
        font-size: 0 !important;
    }

    div[data-testid="stSidebarNav"] li:first-child a span::after {
        content: "Home";
        font-size: 0.95rem !important;
        font-weight: 600;
    }

    button[data-testid="stSidebarCollapseButton"] {
        color: #8E9B90 !important;
        transition: color 0.2s ease;
    }

    button[data-testid="stSidebarCollapseButton"]:hover {
        color: #00FF87 !important;
    }
    </style>
    """, unsafe_allow_html=True)
