"""
Processing / Loading Page – BusinessPulse AI
Runs the real analysis and shows animated progress.
"""

import time
import streamlit as st
from modules.styles import render_logo
from modules.website import analyze_website
from modules.sentiment import analyze_sentiment
from modules.recommendation import generate_recommendations
from modules.utils import compute_overall_score, get_health_label, sanitize_url


STEPS = [
    ("🌐", "Connecting to Website…",          0.10),
    ("🔍", "Scanning HTML Structure…",         0.22),
    ("🔒", "Checking HTTPS & Trust Signals…",  0.35),
    ("🏷️",  "Analysing SEO Metadata…",         0.48),
    ("📱", "Testing Mobile Compatibility…",    0.60),
    ("💬", "Running NLP Sentiment Engine…",    0.72),
    ("🤖", "Generating AI Recommendations…",  0.84),
    ("📊", "Preparing Your Dashboard…",        0.94),
    ("✅", "Analysis Complete!",              1.00),
]


def render_processing():
    render_logo()

    # Guard: if no data in session, redirect to analysis
    if "website_url" not in st.session_state:
        st.session_state.page = "analysis"
        st.rerun()

    business_name = st.session_state.get("business_name", "Your Business")
    url           = sanitize_url(st.session_state.get("website_url", ""))
    reviews       = st.session_state.get("reviews", "")

    st.markdown(
        f"""
        <div class="fade-in" style="text-align:center; padding:2rem 0 1.5rem 0;">
            <p class="tagline">Processing</p>
            <h1 class="section-title" style="font-size:2.2rem;">Analysing {business_name}</h1>
            <p class="subtitle">Our AI is hard at work — this usually takes 15–40 seconds.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Progress UI ───────────────────────────────────────────────────────────
    progress_bar  = st.progress(0)
    step_display  = st.empty()
    status_detail = st.empty()

    # ── ACTUAL ANALYSIS ───────────────────────────────────────────────────────
    # Step 1–5: Website analysis (happens once)
    step_display.markdown(
        f"""
        <div class="glass-card" style="max-width:600px;margin:1.5rem auto;text-align:center;">
            <div style="font-size:2.5rem;margin-bottom:0.5rem;">🌐</div>
            <div style="font-weight:600;font-size:1.1rem;color:#0D0D0D;">Connecting to Website…</div>
            <div style="font-size:0.85rem;color:#6A6A6A;margin-top:0.3rem;">{url}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    progress_bar.progress(0.05)

    # Run website analysis (real HTTP call)
    website_result = analyze_website(url)

    # Animate through steps 1–5 with fake delays
    for icon, label, pct in STEPS[:5]:
        progress_bar.progress(pct)
        step_display.markdown(
            f"""
            <div class="glass-card" style="max-width:600px;margin:1.5rem auto;text-align:center;">
                <div style="font-size:2.5rem;margin-bottom:0.5rem;">{icon}</div>
                <div style="font-weight:600;font-size:1.1rem;color:#0D0D0D;">{label}</div>
                <div style="font-size:0.85rem;color:#6A6A6A;margin-top:0.3rem;">
                    Website score so far: {website_result.get('score', 0)}/100
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        time.sleep(0.5)

    # Step 6: Sentiment analysis (real NLP)
    progress_bar.progress(0.60)
    step_display.markdown(
        """
        <div class="glass-card" style="max-width:600px;margin:1.5rem auto;text-align:center;">
            <div style="font-size:2.5rem;margin-bottom:0.5rem;">💬</div>
            <div style="font-weight:600;font-size:1.1rem;color:#0D0D0D;">Running NLP Sentiment Engine…</div>
            <div style="font-size:0.85rem;color:#6A6A6A;margin-top:0.3rem;">VADER + TextBlob analysis in progress</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    sentiment_result = analyze_sentiment(reviews)
    time.sleep(0.4)

    # Step 7: Recommendations
    progress_bar.progress(0.78)
    step_display.markdown(
        """
        <div class="glass-card" style="max-width:600px;margin:1.5rem auto;text-align:center;">
            <div style="font-size:2.5rem;margin-bottom:0.5rem;">🤖</div>
            <div style="font-weight:600;font-size:1.1rem;color:#0D0D0D;">Generating AI Recommendations…</div>
            <div style="font-size:0.85rem;color:#6A6A6A;margin-top:0.3rem;">Cross-referencing website and sentiment data</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    recommendations = generate_recommendations(website_result, sentiment_result)
    time.sleep(0.4)

    # Step 8: Overall score
    overall_score = compute_overall_score(
        website_result.get("score", 0),
        sentiment_result.get("sentiment_score", 50),
    )
    health_label = get_health_label(overall_score)

    for icon, label, pct in STEPS[6:]:
        progress_bar.progress(pct)
        step_display.markdown(
            f"""
            <div class="glass-card" style="max-width:600px;margin:1.5rem auto;text-align:center;">
                <div style="font-size:2.5rem;margin-bottom:0.5rem;">{icon}</div>
                <div style="font-weight:600;font-size:1.1rem;color:#0D0D0D;">{label}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        time.sleep(0.45)

    # Completion flash
    step_display.markdown(
        f"""
        <div style="max-width:600px;margin:1.5rem auto;text-align:center;
                    background:linear-gradient(135deg,rgba(166,27,27,0.08),rgba(248,244,236,0.95));
                    border:2px solid rgba(166,27,27,0.20);border-radius:24px;padding:2.5rem;">
            <div style="font-size:3rem;margin-bottom:0.8rem;">✅</div>
            <div style="font-family:'Playfair Display',serif;font-size:2rem;font-weight:900;
                        color:#A61B1B;">{overall_score:.0f}</div>
            <div style="font-size:0.82rem;text-transform:uppercase;letter-spacing:0.12em;
                        color:#4A4A4A;font-weight:600;">Business Health Score</div>
            <div style="margin-top:0.8rem;font-size:1rem;font-weight:600;color:#0D0D0D;">
                Analysis Complete — Rating: {health_label}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    progress_bar.progress(1.0)

    # ── Store results ──────────────────────────────────────────────────────────
    st.session_state.website_result    = website_result
    st.session_state.sentiment_result  = sentiment_result
    st.session_state.recommendations   = recommendations
    st.session_state.overall_score     = overall_score
    st.session_state.health_label      = health_label

    time.sleep(1.2)

    st.session_state.page = "results"
    st.rerun()
