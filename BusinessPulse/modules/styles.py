"""
Shared CSS / style injector for BusinessPulse AI.
Call inject_css() at the top of every page.
"""

import streamlit as st


BRAND = {
    "cream": "#F8F4EC",
    "red": "#A61B1B",
    "red_dark": "#7A1414",
    "red_light": "#C93333",
    "black": "#0D0D0D",
    "grey_dark": "#1A1A1A",
    "grey_mid": "#4A4A4A",
    "grey_light": "#8A8A8A",
    "white": "#FFFFFF",
}


def inject_css():
    st.markdown(
        f"""
        <style>
        /* ── Google Fonts ── */
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=Inter:wght@300;400;500;600;700&display=swap');

        /* ── Root Tokens ── */
        :root {{
            --cream: {BRAND['cream']};
            --red: {BRAND['red']};
            --red-dark: {BRAND['red_dark']};
            --red-light: {BRAND['red_light']};
            --black: {BRAND['black']};
        }}

        /* ── Global Reset ── */
        html, body, [data-testid="stAppViewContainer"] {{
            background-color: var(--cream) !important;
            font-family: 'Inter', sans-serif;
            color: var(--black);
        }}
        [data-testid="stHeader"] {{
            background: transparent !important;
            box-shadow: none !important;
        }}
        [data-testid="stSidebar"] {{
            background: var(--cream) !important;
            border-right: 1px solid rgba(166,27,27,0.12) !important;
        }}
        .block-container {{
            padding-top: 2rem !important;
            padding-bottom: 4rem !important;
            max-width: 1100px !important;
        }}

        /* ── Typography ── */
        .display-title {{
            font-family: 'Playfair Display', serif;
            font-size: clamp(3rem, 7vw, 6rem);
            font-weight: 900;
            line-height: 1.05;
            color: var(--black);
            letter-spacing: -0.02em;
        }}
        .display-title span {{
            color: var(--red);
        }}
        .section-title {{
            font-family: 'Playfair Display', serif;
            font-size: 1.9rem;
            font-weight: 700;
            color: var(--black);
            margin-bottom: 0.25rem;
        }}
        .subtitle {{
            font-family: 'Inter', sans-serif;
            font-size: 1.15rem;
            font-weight: 400;
            color: {BRAND['grey_mid']};
            letter-spacing: 0.01em;
        }}
        .tagline {{
            font-family: 'Inter', sans-serif;
            font-size: 0.85rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.18em;
            color: var(--red);
        }}

        /* ── Premium Card ── */
        .pulse-card {{
            background: rgba(255,255,255,0.72);
            border: 1px solid rgba(166,27,27,0.10);
            border-radius: 20px;
            padding: 2rem;
            box-shadow: 0 4px 24px rgba(13,13,13,0.06), 0 1px 4px rgba(166,27,27,0.06);
            backdrop-filter: blur(12px);
            transition: transform 0.22s ease, box-shadow 0.22s ease;
            margin-bottom: 1.2rem;
        }}
        .pulse-card:hover {{
            transform: translateY(-3px);
            box-shadow: 0 12px 40px rgba(13,13,13,0.10), 0 2px 8px rgba(166,27,27,0.10);
        }}

        /* ── Glass Card ── */
        .glass-card {{
            background: rgba(255,255,255,0.55);
            border: 1px solid rgba(255,255,255,0.60);
            border-radius: 24px;
            padding: 2.4rem;
            box-shadow: 0 8px 32px rgba(13,13,13,0.08);
            backdrop-filter: blur(20px);
        }}

        /* ── Score Badge ── */
        .score-badge {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 120px;
            height: 120px;
            border-radius: 50%;
            font-family: 'Playfair Display', serif;
            font-size: 2.2rem;
            font-weight: 900;
            border: 4px solid var(--red);
            background: linear-gradient(135deg, rgba(166,27,27,0.08), rgba(248,244,236,0.9));
            color: var(--red);
            box-shadow: 0 4px 20px rgba(166,27,27,0.20);
        }}

        /* ── Metric Box ── */
        .metric-box {{
            background: white;
            border-radius: 16px;
            padding: 1.4rem 1.6rem;
            text-align: center;
            border: 1px solid rgba(166,27,27,0.08);
            box-shadow: 0 2px 12px rgba(13,13,13,0.05);
        }}
        .metric-value {{
            font-family: 'Playfair Display', serif;
            font-size: 2.4rem;
            font-weight: 900;
            color: var(--red);
            line-height: 1;
        }}
        .metric-label {{
            font-size: 0.78rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.12em;
            color: {BRAND['grey_mid']};
            margin-top: 0.3rem;
        }}

        /* ── Red Primary Button ── */
        .stButton > button {{
            background: linear-gradient(135deg, var(--red), var(--red-dark)) !important;
            color: white !important;
            border: none !important;
            border-radius: 50px !important;
            padding: 0.75rem 2.5rem !important;
            font-family: 'Inter', sans-serif !important;
            font-weight: 600 !important;
            font-size: 1rem !important;
            letter-spacing: 0.04em !important;
            cursor: pointer !important;
            transition: all 0.22s ease !important;
            box-shadow: 0 4px 16px rgba(166,27,27,0.30) !important;
        }}
        .stButton > button:hover {{
            transform: translateY(-2px) !important;
            box-shadow: 0 8px 24px rgba(166,27,27,0.40) !important;
            background: linear-gradient(135deg, var(--red-light), var(--red)) !important;
        }}
        .stButton > button:active {{
            transform: translateY(0px) !important;
        }}

        /* ── Input Fields ── */
        .stTextInput > div > div > input,
        .stSelectbox > div > div > div,
        .stTextArea > div > div > textarea {{
            background: rgba(255,255,255,0.80) !important;
            border: 1.5px solid rgba(166,27,27,0.18) !important;
            border-radius: 12px !important;
            font-family: 'Inter', sans-serif !important;
            color: var(--black) !important;
            transition: border-color 0.18s ease, box-shadow 0.18s ease !important;
        }}
        .stTextInput > div > div > input:focus,
        .stTextArea > div > div > textarea:focus {{
            border-color: var(--red) !important;
            box-shadow: 0 0 0 3px rgba(166,27,27,0.12) !important;
        }}

        /* ── Progress bar ── */
        .stProgress > div > div > div {{
            background: linear-gradient(90deg, var(--red), var(--red-light)) !important;
            border-radius: 4px !important;
        }}
        .stProgress > div > div {{
            background: rgba(166,27,27,0.10) !important;
            border-radius: 4px !important;
        }}

        /* ── Divider ── */
        .red-divider {{
            border: none;
            border-top: 2px solid var(--red);
            opacity: 0.15;
            margin: 2rem 0;
        }}
        .thin-divider {{
            border: none;
            border-top: 1px solid rgba(13,13,13,0.08);
            margin: 1.2rem 0;
        }}

        /* ── Check item ── */
        .check-pass {{
            color: #22863a;
            font-weight: 600;
        }}
        .check-fail {{
            color: var(--red);
            font-weight: 600;
        }}

        /* ── Rec Card ── */
        .rec-card {{
            background: white;
            border-left: 4px solid var(--red);
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 2px 10px rgba(13,13,13,0.05);
        }}

        /* ── Nav bar ── */
        .nav-bar {{
            display: flex;
            gap: 0.6rem;
            align-items: center;
            margin-bottom: 2.5rem;
            flex-wrap: wrap;
        }}
        .nav-pill {{
            font-family: 'Inter', sans-serif;
            font-size: 0.82rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.10em;
            padding: 0.45rem 1.2rem;
            border-radius: 50px;
            cursor: pointer;
            transition: all 0.18s ease;
            border: 1.5px solid rgba(166,27,27,0.20);
            background: transparent;
            color: {BRAND['grey_mid']};
        }}
        .nav-pill.active {{
            background: var(--red);
            color: white;
            border-color: var(--red);
        }}

        /* ── Animations ── */
        @keyframes fadeInUp {{
            from {{ opacity: 0; transform: translateY(24px); }}
            to   {{ opacity: 1; transform: translateY(0); }}
        }}
        @keyframes pulse-ring {{
            0%   {{ box-shadow: 0 0 0 0 rgba(166,27,27,0.35); }}
            70%  {{ box-shadow: 0 0 0 14px rgba(166,27,27,0); }}
            100% {{ box-shadow: 0 0 0 0 rgba(166,27,27,0); }}
        }}
        .fade-in {{ animation: fadeInUp 0.55s ease forwards; }}
        .pulse-anim {{ animation: pulse-ring 2s infinite; }}

        /* ── Streamlit overrides ── */
        [data-testid="stMetricValue"] {{
            font-family: 'Playfair Display', serif !important;
            font-size: 2rem !important;
            color: var(--red) !important;
        }}
        div[data-testid="metric-container"] {{
            background: white;
            border-radius: 16px;
            padding: 1rem 1.2rem;
            border: 1px solid rgba(166,27,27,0.10);
            box-shadow: 0 2px 10px rgba(13,13,13,0.04);
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_logo():
    """Render the top-left brand wordmark."""
    st.markdown(
        """
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:1.5rem;">
            <div style="width:36px;height:36px;background:linear-gradient(135deg,#A61B1B,#7A1414);
                        border-radius:10px;display:flex;align-items:center;justify-content:center;">
                <span style="color:white;font-weight:900;font-size:1rem;font-family:'Playfair Display',serif;">B</span>
            </div>
            <span style="font-family:'Inter',sans-serif;font-weight:700;font-size:1.05rem;
                         letter-spacing:0.08em;text-transform:uppercase;color:#0D0D0D;">
                BusinessPulse <span style="color:#A61B1B;">AI</span>
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_nav(current_page: str):
    """Render navigation pills."""
    pages = {
        "🏠 Home": "landing",
        "📋 Analysis": "analysis",
        "📊 Results": "results",
        "ℹ️ About": "about",
    }
    nav_html = '<div class="nav-bar">'
    for label, page_key in pages.items():
        active = "active" if current_page == page_key else ""
        nav_html += f'<span class="nav-pill {active}">{label}</span>'
    nav_html += "</div>"
    st.markdown(nav_html, unsafe_allow_html=True)
