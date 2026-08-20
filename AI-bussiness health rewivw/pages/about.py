"""
About Page – BusinessPulse AI
"""

import streamlit as st
from modules.styles import render_logo


def render_about():
    render_logo()

    col_nav, _ = st.columns([1, 5])
    with col_nav:
        if st.button("← Home", key="back_home_about"):
            st.session_state.page = "landing"
            st.rerun()

    st.markdown(
        """
        <div class="fade-in" style="margin-bottom:2rem;">
            <p class="tagline">About This Project</p>
            <h1 class="section-title" style="font-size:2.4rem;">BusinessPulse AI</h1>
            <p class="subtitle">An AI-powered Business Health Review Platform</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown('<hr class="thin-divider">', unsafe_allow_html=True)

    # ── Overview ─────────────────────────────────────────────────────────────
    col_a, col_b = st.columns([1.4, 1], gap="large")
    with col_a:
        st.markdown(
            """
            <div class="glass-card">
                <h3 style="margin-bottom:0.8rem;color:#A61B1B;">Project Overview</h3>
                <p style="font-size:0.92rem;line-height:1.75;color:#3A3A3A;">
                    BusinessPulse AI is a production-quality SaaS MVP that helps business owners
                    understand the health of their online presence in under 60 seconds. It combines
                    real HTTP-based website inspection with Natural Language Processing to deliver
                    a comprehensive, scored Business Health Report — complete with actionable
                    recommendations and a downloadable PDF.
                </p>
                <p style="font-size:0.92rem;line-height:1.75;color:#3A3A3A;margin-top:0.8rem;">
                    The platform is entirely Python-based, built on Streamlit, and requires no
                    external API keys or paid services — making it instantly deployable for any
                    small-to-medium business.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_b:
        st.markdown(
            """
            <div class="pulse-card">
                <h4 style="margin-bottom:1rem;color:#A61B1B;">Tech Stack</h4>
            """,
            unsafe_allow_html=True,
        )
        stack = [
            ("🐍", "Python 3.10+",         "Core language"),
            ("⚡", "Streamlit",            "Web framework"),
            ("🌐", "Requests + BS4",       "Website scraping"),
            ("🤖", "VADER Sentiment",      "NLP engine"),
            ("📝", "TextBlob",             "Supplementary NLP"),
            ("📊", "Plotly",               "Interactive charts"),
            ("📄", "FPDF2",               "PDF generation"),
            ("🔢", "Pandas",              "Data handling"),
        ]
        for icon, name, role in stack:
            st.markdown(
                f"""
                <div style="display:flex;align-items:center;gap:0.8rem;
                            padding:0.5rem 0;border-bottom:1px solid rgba(0,0,0,0.05);">
                    <span style="font-size:1.1rem;">{icon}</span>
                    <div style="flex:1;">
                        <span style="font-weight:600;font-size:0.9rem;">{name}</span>
                        <span style="font-size:0.8rem;color:#6A6A6A;margin-left:0.5rem;">{role}</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── Features ─────────────────────────────────────────────────────────────
    st.markdown('<h2 class="section-title" style="text-align:center;">Features</h2>', unsafe_allow_html=True)

    features = [
        {
            "icon": "🌐",
            "title": "Real Website Analysis",
            "desc": (
                "Performs live HTTP requests to inspect HTTPS status, page title, meta description, "
                "mobile viewport, H1 headings, image ALT tags, contact details, broken images, "
                "and SEO tags — generating a score out of 100."
            ),
        },
        {
            "icon": "💬",
            "title": "NLP Sentiment Engine",
            "desc": (
                "Uses VADER (Valence Aware Dictionary for sEntiment Reasoning) and TextBlob "
                "to classify customer reviews as Positive, Neutral, or Negative. "
                "Extracts top positive themes and complaint themes automatically."
            ),
        },
        {
            "icon": "🤖",
            "title": "AI Recommendation Engine",
            "desc": (
                "Generates exactly 3 context-aware, prioritized recommendations by combining "
                "website analysis results with sentiment scores. Every recommendation is unique "
                "to the specific business data — never generic."
            ),
        },
        {
            "icon": "📊",
            "title": "Interactive Dashboard",
            "desc": (
                "Displays results through Plotly gauge charts, donut charts, bar charts, "
                "and progress bars — all rendered in a premium editorial design."
            ),
        },
        {
            "icon": "📄",
            "title": "PDF Report Generation",
            "desc": (
                "Generates a professionally formatted downloadable PDF using FPDF2, "
                "including all scores, website findings, sentiment analysis, "
                "and top recommendations."
            ),
        },
    ]
    feat_cols = st.columns(3)
    for i, feat in enumerate(features):
        with feat_cols[i % 3]:
            st.markdown(
                f"""
                <div class="pulse-card" style="min-height:180px;">
                    <div style="font-size:2rem;margin-bottom:0.5rem;">{feat['icon']}</div>
                    <div style="font-weight:700;font-size:0.98rem;color:#0D0D0D;margin-bottom:0.5rem;">
                        {feat['title']}
                    </div>
                    <div style="font-size:0.82rem;color:#4A4A4A;line-height:1.65;">
                        {feat['desc']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── Architecture ──────────────────────────────────────────────────────────
    st.markdown('<h2 class="section-title">Architecture</h2>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="glass-card" style="font-family:'Inter',monospace;font-size:0.88rem;color:#3A3A3A;line-height:1.9;">
            <strong style="color:#A61B1B;">businesspulse-ai/</strong><br>
            &nbsp;&nbsp;├── <strong>app.py</strong> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Main entry point, session-state router<br>
            &nbsp;&nbsp;├── <strong>requirements.txt</strong> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← All Python dependencies<br>
            &nbsp;&nbsp;│<br>
            &nbsp;&nbsp;├── <strong>modules/</strong><br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── styles.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Design system, CSS injection<br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── website.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← HTTP website scanner (10 checks)<br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── sentiment.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← VADER + TextBlob NLP engine<br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── recommendation.py← Contextual recommendation engine<br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;├── report.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← FPDF2 PDF generator<br>
            &nbsp;&nbsp;│&nbsp;&nbsp;&nbsp;└── utils.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Score computation, utilities<br>
            &nbsp;&nbsp;│<br>
            &nbsp;&nbsp;└── <strong>pages/</strong><br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── landing.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Hero, how-it-works, features<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── analysis.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Input form<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── processing.py &nbsp;&nbsp;&nbsp;← Animated loading + real analysis<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;├── results.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← Full dashboard<br>
            &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;└── about.py &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;← This page
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── Machine Learning ──────────────────────────────────────────────────────
    st.markdown('<h2 class="section-title">Machine Learning Used</h2>', unsafe_allow_html=True)
    col_ml1, col_ml2 = st.columns(2, gap="large")

    with col_ml1:
        st.markdown(
            """
            <div class="glass-card">
                <h4 style="color:#A61B1B;margin-bottom:0.6rem;">VADER Sentiment Analysis</h4>
                <p style="font-size:0.88rem;color:#3A3A3A;line-height:1.65;">
                    VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon
                    and rule-based sentiment analysis tool specifically designed for social media text.
                    It handles slang, emojis, punctuation emphasis, and degree modifiers.
                    Each review receives compound, positive, neutral, and negative scores.
                </p>
                <div style="margin-top:0.8rem;padding:0.6rem 1rem;background:rgba(166,27,27,0.06);
                            border-radius:8px;font-size:0.82rem;color:#4A4A4A;">
                    <strong>Compound score:</strong> −1.0 (most negative) to +1.0 (most positive)<br>
                    <strong>Threshold:</strong> ≥0.05 = Positive, ≤−0.05 = Negative
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_ml2:
        st.markdown(
            """
            <div class="glass-card">
                <h4 style="color:#A61B1B;margin-bottom:0.6rem;">TextBlob Pattern Analysis</h4>
                <p style="font-size:0.88rem;color:#3A3A3A;line-height:1.65;">
                    TextBlob uses a pattern-based NLP library to extract polarity (−1 to +1)
                    and subjectivity (0 to 1) from text. It provides a cross-validation signal
                    for VADER scores and enables basic noun phrase extraction for theme detection.
                </p>
                <div style="margin-top:0.8rem;padding:0.6rem 1rem;background:rgba(166,27,27,0.06);
                            border-radius:8px;font-size:0.82rem;color:#4A4A4A;">
                    <strong>Polarity:</strong> −1.0 (negative) to +1.0 (positive)<br>
                    <strong>Usage:</strong> Supplementary signal, theme detection
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── Future Scope ──────────────────────────────────────────────────────────
    st.markdown('<h2 class="section-title">Future Scope</h2>', unsafe_allow_html=True)
    future = [
        ("🗺️", "Google Maps / Places API", "Pull live reviews from Google automatically"),
        ("📈", "Competitor Benchmarking", "Compare against industry averages"),
        ("🔄", "Scheduled Re-analysis", "Track health score changes over time"),
        ("🤖", "GPT-Powered Recommendations", "More nuanced, LLM-driven action plans"),
        ("📧", "Email Report Delivery", "Send PDF reports directly to inbox"),
        ("🌍", "Multi-language Sentiment", "Support non-English reviews"),
    ]
    future_cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(future):
        with future_cols[i % 3]:
            st.markdown(
                f"""
                <div style="background:rgba(255,255,255,0.6);border-radius:14px;
                            padding:1.2rem;margin-bottom:1rem;
                            border:1px solid rgba(166,27,27,0.08);">
                    <div style="font-size:1.5rem;margin-bottom:0.4rem;">{icon}</div>
                    <div style="font-weight:700;font-size:0.9rem;color:#0D0D0D;">{title}</div>
                    <div style="font-size:0.80rem;color:#6A6A6A;margin-top:0.25rem;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Footer ─────────────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="text-align:center;margin-top:3rem;padding-top:1.5rem;
                    border-top:1px solid rgba(13,13,13,0.08);">
            <p style="font-size:0.82rem;color:#8A8A8A;">
                Built with ❤️ using Python, Streamlit, VADER NLP, and Plotly
            </p>
            <p class="tagline" style="margin-top:0.4rem;">
                Know Your Business. Improve with Confidence.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
