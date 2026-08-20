"""
BusinessPulse AI – Main Entry Point
Run with: streamlit run app.py
"""

import streamlit as st

# ── Page config must be the FIRST Streamlit call ──────────────────────────────
st.set_page_config(
    page_title="BusinessPulse AI",
    page_icon="🔴",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Inject shared CSS ─────────────────────────────────────────────────────────
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from modules.styles import inject_css
inject_css()

# ── Session state router ───────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = "landing"

# ── Page imports ───────────────────────────────────────────────────────────────
from pages.landing    import render_landing
from pages.analysis   import render_analysis
from pages.processing import render_processing
from pages.results    import render_results
from pages.about      import render_about

# ── Router ─────────────────────────────────────────────────────────────────────
page = st.session_state.page

if page == "landing":
    render_landing()
elif page == "analysis":
    render_analysis()
elif page == "processing":
    render_processing()
elif page == "results":
    render_results()
elif page == "about":
    render_about()
else:
    st.session_state.page = "landing"
    st.rerun()
