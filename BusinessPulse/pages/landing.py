"""
Landing Page – BusinessPulse AI
"""

import streamlit as st
from modules.styles import render_logo


def render_landing():
    render_logo()

    # ── Hero Section ─────────────────────────────────────────────────────────
    col_hero, col_space = st.columns([2, 1])

    with col_hero:
        st.markdown(
            """
            <div class="fade-in" style="padding-top:2.5rem;">
                <p class="tagline">AI-Powered Business Intelligence</p>
                <h1 class="display-title" style="margin:0.4rem 0 0.8rem 0;">
                    Business<span>Pulse</span><br>AI
                </h1>
                <p class="subtitle" style="font-size:1.3rem; max-width:540px; margin-bottom:2.5rem;">
                    Know Your Business.<br>
                    <em>Improve with Confidence.</em>
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="fade-in" style="display:flex; gap:2.5rem; margin-bottom:3rem; flex-wrap:wrap;">
                <div style="text-align:center;">
                    <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:900;color:#A61B1B;">10+</div>
                    <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.12em;color:#4A4A4A;font-weight:600;">Website Checks</div>
                </div>
                <div style="text-align:center;">
                    <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:900;color:#A61B1B;">NLP</div>
                    <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.12em;color:#4A4A4A;font-weight:600;">Sentiment Engine</div>
                </div>
                <div style="text-align:center;">
                    <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:900;color:#A61B1B;">AI</div>
                    <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.12em;color:#4A4A4A;font-weight:600;">Recommendations</div>
                </div>
                <div style="text-align:center;">
                    <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:900;color:#A61B1B;">PDF</div>
                    <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.12em;color:#4A4A4A;font-weight:600;">Instant Report</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if st.button("→  Start Analysis", key="cta_start", use_container_width=False):
            st.session_state.page = "analysis"
            st.rerun()

        st.markdown(
            """
            <p style="font-size:0.80rem;color:#8A8A8A;margin-top:1rem;">
                No account required &nbsp;·&nbsp; Free to use &nbsp;·&nbsp; Results in under 60 seconds
            </p>
            """,
            unsafe_allow_html=True,
        )

    # ── Decorative right column ───────────────────────────────────────────────
    with col_space:
        st.markdown(
            """
            <div style="padding-top:3rem;">
                <div style="
                    width:100%; aspect-ratio:1/1.1; max-width:360px; margin:auto;
                    background: linear-gradient(135deg, rgba(166,27,27,0.06) 0%, rgba(248,244,236,0.8) 100%);
                    border-radius: 32px;
                    border: 1px solid rgba(166,27,27,0.12);
                    display:flex; flex-direction:column; align-items:center; justify-content:center;
                    gap:1.2rem; padding:2rem;
                    box-shadow: 0 20px 60px rgba(13,13,13,0.08);
                ">
                    <div style="font-family:'Playfair Display',serif;font-size:4rem;font-weight:900;color:#A61B1B;line-height:1;">89</div>
                    <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.15em;color:#4A4A4A;font-weight:600;">Business Health Score</div>
                    <div style="width:80%;height:6px;background:rgba(166,27,27,0.10);border-radius:3px;overflow:hidden;">
                        <div style="width:89%;height:100%;background:linear-gradient(90deg,#A61B1B,#C93333);border-radius:3px;"></div>
                    </div>
                    <div style="
                        background:#A61B1B;color:white;
                        border-radius:50px;padding:0.4rem 1.2rem;
                        font-size:0.82rem;font-weight:700;letter-spacing:0.08em;
                    ">EXCELLENT</div>
                    <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;width:100%;margin-top:0.5rem;">
                        <div style="background:rgba(255,255,255,0.7);border-radius:12px;padding:0.8rem;text-align:center;">
                            <div style="font-weight:700;color:#A61B1B;font-size:1.3rem;">92</div>
                            <div style="font-size:0.68rem;color:#6A6A6A;text-transform:uppercase;letter-spacing:0.1em;">Website</div>
                        </div>
                        <div style="background:rgba(255,255,255,0.7);border-radius:12px;padding:0.8rem;text-align:center;">
                            <div style="font-weight:700;color:#A61B1B;font-size:1.3rem;">84</div>
                            <div style="font-size:0.68rem;color:#6A6A6A;text-transform:uppercase;letter-spacing:0.1em;">Sentiment</div>
                        </div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── How it works ──────────────────────────────────────────────────────────
    st.markdown('<p class="tagline" style="text-align:center;">How It Works</p>', unsafe_allow_html=True)
    st.markdown(
        '<h2 class="section-title" style="text-align:center;margin-bottom:2.5rem;">Three Steps to Clarity</h2>',
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    steps = [
        ("01", "Submit Your Details", "Enter your business name, website URL, category, and paste in customer reviews."),
        ("02", "AI Runs the Analysis", "Our engine scans your website, runs NLP sentiment analysis, and cross-references the data."),
        ("03", "Get Your Health Report", "Receive a scored dashboard with charts, recommendations, and a downloadable PDF."),
    ]
    for col, (num, title, desc) in zip(cols, steps):
        with col:
            st.markdown(
                f"""
                <div class="pulse-card" style="text-align:center;">
                    <div style="font-family:'Playfair Display',serif;font-size:3rem;font-weight:900;
                                color:rgba(166,27,27,0.15);line-height:1;margin-bottom:0.5rem;">{num}</div>
                    <div style="font-weight:700;font-size:1.05rem;color:#0D0D0D;margin-bottom:0.5rem;">{title}</div>
                    <div style="font-size:0.88rem;color:#4A4A4A;line-height:1.6;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ── Features strip ────────────────────────────────────────────────────────
    st.markdown(
        '<h2 class="section-title" style="text-align:center;margin-bottom:2rem;">What We Analyse</h2>',
        unsafe_allow_html=True,
    )
    features = [
        ("🔒", "HTTPS Security"),
        ("🔍", "SEO Metadata"),
        ("📱", "Mobile Viewport"),
        ("📧", "Contact Info"),
        ("🖼️", "Image ALT Tags"),
        ("💬", "Customer Sentiment"),
        ("📊", "Health Scoring"),
        ("📄", "PDF Report"),
    ]
    feat_cols = st.columns(4)
    for i, (icon, label) in enumerate(features):
        with feat_cols[i % 4]:
            st.markdown(
                f"""
                <div style="display:flex;align-items:center;gap:0.7rem;margin-bottom:1rem;
                            background:rgba(255,255,255,0.6);border-radius:12px;padding:0.9rem 1rem;
                            border:1px solid rgba(166,27,27,0.08);">
                    <span style="font-size:1.4rem;">{icon}</span>
                    <span style="font-size:0.88rem;font-weight:600;color:#0D0D0D;">{label}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # ── Footer CTA ────────────────────────────────────────────────────────────
    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)
    _, cta_col, _ = st.columns([1, 2, 1])
    with cta_col:
        st.markdown(
            """
            <div style="text-align:center;margin:2rem 0;">
                <p class="section-title" style="font-size:1.6rem;">Ready to Uncover Your Business Health?</p>
                <p style="color:#4A4A4A;margin-bottom:1.5rem;">It takes less than 2 minutes. No sign-up required.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.button("→  Analyse My Business", key="cta_bottom", use_container_width=True):
            st.session_state.page = "analysis"
            st.rerun()

    # ── Minimal footer ─────────────────────────────────────────────────────────
    st.markdown(
        """
        <div style="text-align:center;margin-top:3rem;padding-top:1.5rem;
                    border-top:1px solid rgba(13,13,13,0.08);">
            <span style="font-size:0.78rem;color:#8A8A8A;letter-spacing:0.08em;">
                © 2024 BusinessPulse AI &nbsp;·&nbsp; Built with Python + Streamlit
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
