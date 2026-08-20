"""
Results Dashboard – BusinessPulse AI
Full professional analytics dashboard.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from modules.styles import render_logo
from modules.utils import get_health_color, get_health_label, priority_label
from modules.report import generate_pdf_report


# ── Chart helpers ─────────────────────────────────────────────────────────────

def make_gauge(score: float, label: str = "Score") -> go.Figure:
    color = get_health_color(score)
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        domain={"x": [0, 1], "y": [0, 1]},
        title={"text": label, "font": {"size": 14, "family": "Inter", "color": "#4A4A4A"}},
        number={"font": {"size": 42, "family": "Playfair Display", "color": color}, "suffix": ""},
        gauge={
            "axis": {
                "range": [0, 100],
                "tickwidth": 1,
                "tickcolor": "#CCCCCC",
                "tickfont": {"size": 10},
            },
            "bar": {"color": color, "thickness": 0.25},
            "bgcolor": "rgba(248,244,236,0.5)",
            "borderwidth": 0,
            "steps": [
                {"range": [0, 40],  "color": "rgba(166,27,27,0.08)"},
                {"range": [40, 60], "color": "rgba(180,140,0,0.08)"},
                {"range": [60, 80], "color": "rgba(34,139,34,0.08)"},
                {"range": [80, 100],"color": "rgba(34,139,34,0.14)"},
            ],
            "threshold": {
                "line": {"color": color, "width": 3},
                "thickness": 0.75,
                "value": score,
            },
        },
    ))
    fig.update_layout(
        height=220,
        margin=dict(l=20, r=20, t=30, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter"},
    )
    return fig


def make_sentiment_donut(pos: float, neu: float, neg: float) -> go.Figure:
    labels = ["Positive", "Neutral", "Negative"]
    values = [pos, neu, neg]
    colors = ["#22863a", "#e36209", "#A61B1B"]

    fig = go.Figure(go.Pie(
        labels=labels,
        values=values,
        hole=0.62,
        marker=dict(colors=colors, line=dict(color="white", width=3)),
        textinfo="label+percent",
        textfont=dict(size=12, family="Inter"),
        hovertemplate="%{label}: %{value:.1f}%<extra></extra>",
    ))
    fig.add_annotation(
        text=f"{pos:.0f}%<br><span style='font-size:11px'>Positive</span>",
        x=0.5, y=0.5,
        font=dict(size=18, family="Playfair Display, serif", color="#22863a"),
        showarrow=False,
    )
    fig.update_layout(
        height=280,
        margin=dict(l=10, r=10, t=20, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom", y=-0.15,
            xanchor="center", x=0.5,
            font=dict(size=11),
        ),
    )
    return fig


def make_website_bar(checks: dict) -> go.Figure:
    names  = list(checks.keys())
    passed = [1 if v["passed"] else 0 for v in checks.values()]
    colors = ["#22863a" if p else "#A61B1B" for p in passed]

    fig = go.Figure(go.Bar(
        x=names,
        y=passed,
        marker_color=colors,
        text=["✅ Pass" if p else "❌ Fail" for p in passed],
        textposition="outside",
        textfont=dict(size=11, family="Inter"),
        hovertemplate="%{x}<extra></extra>",
    ))
    fig.update_layout(
        height=260,
        margin=dict(l=10, r=10, t=20, b=80),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(visible=False, range=[0, 1.4]),
        xaxis=dict(tickangle=-30, tickfont=dict(size=10)),
        bargap=0.35,
    )
    return fig


def make_score_comparison(website_score: float, sentiment_score: float, overall_score: float) -> go.Figure:
    categories = ["Website Health", "Customer Sentiment", "Overall Score"]
    values     = [website_score, sentiment_score, overall_score]
    colors     = [get_health_color(v) for v in values]

    fig = go.Figure()
    for cat, val, col in zip(categories, values, colors):
        fig.add_trace(go.Bar(
            x=[cat], y=[val],
            name=cat,
            marker_color=col,
            text=[f"{val:.0f}"],
            textposition="outside",
            textfont=dict(size=13, family="Playfair Display"),
            width=0.4,
        ))

    fig.update_layout(
        height=260,
        margin=dict(l=10, r=10, t=20, b=20),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(range=[0, 115], showgrid=True, gridcolor="rgba(0,0,0,0.06)", tickfont=dict(size=10)),
        xaxis=dict(tickfont=dict(size=11)),
        showlegend=False,
        bargroupgap=0.2,
    )
    return fig


# ── Main render ───────────────────────────────────────────────────────────────

def render_results():
    render_logo()

    # Guard
    if "website_result" not in st.session_state:
        st.session_state.page = "landing"
        st.rerun()

    business_name    = st.session_state.get("business_name", "Your Business")
    website_url      = st.session_state.get("website_url", "")
    category         = st.session_state.get("category", "")
    website_result   = st.session_state.get("website_result", {})
    sentiment_result = st.session_state.get("sentiment_result", {})
    recommendations  = st.session_state.get("recommendations", [])
    overall_score    = st.session_state.get("overall_score", 0)
    health_label     = st.session_state.get("health_label", "Poor")
    health_color     = get_health_color(overall_score)

    # ── Top nav ──────────────────────────────────────────────────────────────
    nav_col, pdf_col = st.columns([3, 1])
    with nav_col:
        col1, col2 = st.columns([1, 1])
        with col1:
            if st.button("← New Analysis", key="btn_new"):
                for k in ["website_result", "sentiment_result", "recommendations",
                           "overall_score", "health_label"]:
                    st.session_state.pop(k, None)
                st.session_state.page = "analysis"
                st.rerun()
        with col2:
            if st.button("🏠 Home", key="btn_home_r"):
                st.session_state.page = "landing"
                st.rerun()

    with pdf_col:
        try:
            pdf_bytes = generate_pdf_report(
                business_name=business_name,
                website_url=website_url,
                business_category=category,
                website_result=website_result,
                sentiment_result=sentiment_result,
                recommendations=recommendations,
                overall_score=overall_score,
                health_label=health_label,
            )
            st.download_button(
                label="📄 Download PDF",
                data=pdf_bytes,
                file_name=f"BusinessPulse_{business_name.replace(' ','_')}_Report.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        except Exception as e:
            st.error(f"PDF generation error: {e}")

    # ── Page header ───────────────────────────────────────────────────────────
    st.markdown(
        f"""
        <div class="fade-in" style="margin:1rem 0 2rem 0;">
            <p class="tagline">Business Health Report</p>
            <h1 class="section-title" style="font-size:2.2rem;">{business_name}</h1>
            <p style="font-size:0.88rem;color:#6A6A6A;">
                {category} &nbsp;·&nbsp; <a href="{website_url}" target="_blank"
                style="color:#A61B1B;text-decoration:none;">{website_url}</a>
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="thin-divider">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 1 – SCORE OVERVIEW
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown('<p class="tagline">Overview</p>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Business Health Score</h2>', unsafe_allow_html=True)

    col_gauge, col_breakdown, col_meta = st.columns([1.2, 1.2, 1], gap="large")

    with col_gauge:
        st.plotly_chart(
            make_gauge(overall_score, "Overall Health"),
            use_container_width=True,
            config={"displayModeBar": False},
        )
        st.markdown(
            f"""
            <div style="text-align:center;margin-top:-0.8rem;">
                <span style="
                    display:inline-block;background:{health_color};color:white;
                    border-radius:50px;padding:0.35rem 1.4rem;
                    font-weight:700;font-size:0.88rem;letter-spacing:0.10em;
                ">{health_label.upper()}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_breakdown:
        st.plotly_chart(
            make_score_comparison(
                website_result.get("score", 0),
                sentiment_result.get("sentiment_score", 50),
                overall_score,
            ),
            use_container_width=True,
            config={"displayModeBar": False},
        )

    with col_meta:
        w_score = website_result.get("score", 0)
        s_score = sentiment_result.get("sentiment_score", 50)
        passed_checks = sum(1 for c in website_result.get("checks", {}).values() if c["passed"])
        total_checks  = len(website_result.get("checks", {}))
        total_reviews = sentiment_result.get("total_reviews", 0)
        sentiment_overall = sentiment_result.get("overall", "N/A")

        metrics = [
            ("Website Score", f"{w_score}/100", get_health_color(w_score)),
            ("Sentiment Score", f"{s_score:.0f}/100", get_health_color(s_score)),
            ("Checks Passed", f"{passed_checks}/{total_checks}", "#0D0D0D"),
            ("Reviews Analysed", str(total_reviews) if total_reviews else "0", "#0D0D0D"),
            ("Sentiment", sentiment_overall, "#0D0D0D"),
        ]
        for label, val, color in metrics:
            st.markdown(
                f"""
                <div class="metric-box" style="margin-bottom:0.7rem;">
                    <div class="metric-value" style="color:{color};font-size:1.5rem;">{val}</div>
                    <div class="metric-label">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 2 – WEBSITE HEALTH
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown('<p class="tagline">Feature 1</p>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Website Health Analysis</h2>', unsafe_allow_html=True)

    if not website_result.get("reachable", False):
        st.markdown(
            f"""
            <div style="background:rgba(166,27,27,0.07);border:1.5px solid rgba(166,27,27,0.20);
                        border-radius:16px;padding:1.5rem 2rem;margin-bottom:1.5rem;">
                <div style="font-size:1.5rem;margin-bottom:0.4rem;">⚠️</div>
                <div style="font-weight:700;color:#A61B1B;margin-bottom:0.3rem;">Website Could Not Be Reached</div>
                <div style="font-size:0.88rem;color:#4A4A4A;">
                    {website_result.get('error', 'Unknown error')}.<br>
                    The sentiment analysis and recommendations below are still valid.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        col_w1, col_w2 = st.columns([1.5, 1], gap="large")
        with col_w1:
            st.markdown("**Check Results**")
            checks = website_result.get("checks", {})
            for name, data in checks.items():
                icon  = "✅" if data["passed"] else "❌"
                cls   = "check-pass" if data["passed"] else "check-fail"
                label = "PASS" if data["passed"] else "FAIL"
                st.markdown(
                    f"""
                    <div style="display:flex;align-items:flex-start;gap:0.8rem;
                                padding:0.65rem 0;border-bottom:1px solid rgba(0,0,0,0.05);">
                        <span style="font-size:1.1rem;">{icon}</span>
                        <div style="flex:1;">
                            <span style="font-weight:600;font-size:0.92rem;">{name}</span>
                            <span class="{cls}" style="float:right;font-size:0.75rem;
                                                       padding:0.15rem 0.6rem;border-radius:50px;
                                                       background:{'rgba(34,139,34,0.10)' if data['passed'] else 'rgba(166,27,27,0.10)'};">
                                {label}
                            </span>
                            <div style="font-size:0.80rem;color:#6A6A6A;margin-top:0.15rem;">{data['detail']}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        with col_w2:
            st.plotly_chart(
                make_gauge(website_result.get("score", 0), "Website Score"),
                use_container_width=True,
                config={"displayModeBar": False},
            )
            st.plotly_chart(
                make_website_bar(website_result.get("checks", {})),
                use_container_width=True,
                config={"displayModeBar": False},
            )

    # Website score progress bar
    ws = website_result.get("score", 0)
    st.markdown(f"**Website Health Score: {ws}/100**")
    st.progress(ws / 100)

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 3 – SENTIMENT ANALYSIS
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown('<p class="tagline">Feature 2</p>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Customer Sentiment Analysis</h2>', unsafe_allow_html=True)

    total_r = sentiment_result.get("total_reviews", 0)

    if total_r == 0:
        st.info("No customer reviews were provided. Add reviews in the analysis form for sentiment scoring.")
    else:
        col_s1, col_s2 = st.columns([1, 1.4], gap="large")

        with col_s1:
            pos = sentiment_result.get("positive_pct", 0)
            neu = sentiment_result.get("neutral_pct", 0)
            neg = sentiment_result.get("negative_pct", 0)

            st.plotly_chart(
                make_sentiment_donut(pos, neu, neg),
                use_container_width=True,
                config={"displayModeBar": False},
            )
            st.plotly_chart(
                make_gauge(sentiment_result.get("sentiment_score", 50), "Sentiment Score"),
                use_container_width=True,
                config={"displayModeBar": False},
            )

        with col_s2:
            st.markdown(
                f"""
                <div class="glass-card" style="margin-bottom:1rem;">
                    <p style="font-size:0.78rem;text-transform:uppercase;letter-spacing:0.12em;
                               color:#A61B1B;font-weight:600;margin-bottom:0.6rem;">Summary</p>
                    <p style="font-size:0.92rem;color:#0D0D0D;line-height:1.65;">
                        {sentiment_result.get('summary', '')}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Progress bars for sentiment breakdown
            for label, val, color in [
                ("Positive", pos, "#22863a"),
                ("Neutral",  neu, "#e36209"),
                ("Negative", neg, "#A61B1B"),
            ]:
                st.markdown(
                    f"""
                    <div style="margin-bottom:0.9rem;">
                        <div style="display:flex;justify-content:space-between;
                                    font-size:0.85rem;font-weight:600;margin-bottom:0.3rem;">
                            <span>{label}</span>
                            <span style="color:{color};">{val:.1f}%</span>
                        </div>
                        <div style="background:rgba(0,0,0,0.06);border-radius:6px;height:8px;overflow:hidden;">
                            <div style="width:{val}%;height:100%;background:{color};border-radius:6px;
                                         transition:width 0.8s ease;"></div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown(
                f"""
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:0.8rem;margin-top:1rem;">
                    <div class="metric-box">
                        <div style="font-size:1.1rem;margin-bottom:0.2rem;">👍</div>
                        <div class="metric-value" style="font-size:1rem;color:#22863a;">
                            {sentiment_result.get('positive_theme', 'N/A')}
                        </div>
                        <div class="metric-label">Top Positive Theme</div>
                    </div>
                    <div class="metric-box">
                        <div style="font-size:1.1rem;margin-bottom:0.2rem;">👎</div>
                        <div class="metric-value" style="font-size:1rem;color:#A61B1B;">
                            {sentiment_result.get('negative_theme', 'N/A')}
                        </div>
                        <div class="metric-label">Top Complaint Theme</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Review samples
            reviews_list = sentiment_result.get("reviews", [])
            scores_list  = sentiment_result.get("scores", [])
            if reviews_list:
                st.markdown('<hr class="thin-divider">', unsafe_allow_html=True)
                st.markdown("**Review Samples** *(with compound scores)*")
                for rev, sc in zip(reviews_list[:4], scores_list[:4]):
                    compound = sc.get("compound", 0)
                    if compound >= 0.05:
                        dot_color = "#22863a"
                    elif compound <= -0.05:
                        dot_color = "#A61B1B"
                    else:
                        dot_color = "#e36209"
                    st.markdown(
                        f"""
                        <div style="padding:0.6rem 0.8rem;margin-bottom:0.5rem;
                                    background:rgba(255,255,255,0.7);border-radius:10px;
                                    border-left:3px solid {dot_color};">
                            <div style="font-size:0.83rem;color:#0D0D0D;line-height:1.5;">
                                "{rev[:120]}{'…' if len(rev)>120 else ''}"
                            </div>
                            <div style="font-size:0.72rem;color:#8A8A8A;margin-top:0.2rem;">
                                Compound: {compound:+.3f}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 4 – RECOMMENDATIONS
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown('<p class="tagline">Feature 3</p>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Top 3 AI Recommendations</h2>', unsafe_allow_html=True)
    st.markdown(
        '<p style="color:#4A4A4A;margin-bottom:1.5rem;">'
        "Tailored actions based on your website health and customer sentiment."
        "</p>",
        unsafe_allow_html=True,
    )

    for i, rec in enumerate(recommendations, 1):
        priority_colors = {1: "#A61B1B", 2: "#e36209", 3: "#22863a"}
        p_color = priority_colors.get(rec.get("priority", 3), "#22863a")
        p_label = priority_label(rec.get("priority", 3))

        col_num, col_content = st.columns([0.08, 1])
        with col_num:
            st.markdown(
                f"""
                <div style="width:42px;height:42px;border-radius:50%;
                            background:linear-gradient(135deg,#A61B1B,#7A1414);
                            display:flex;align-items:center;justify-content:center;
                            font-family:'Playfair Display',serif;font-weight:900;
                            font-size:1.1rem;color:white;margin-top:0.6rem;">
                    {i}
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col_content:
            st.markdown(
                f"""
                <div class="rec-card">
                    <div style="display:flex;align-items:center;justify-content:space-between;
                                margin-bottom:0.4rem;flex-wrap:wrap;gap:0.4rem;">
                        <div style="font-weight:700;font-size:1.02rem;color:#0D0D0D;">
                            {rec.get('icon','🔧')} &nbsp;{rec.get('title','')}
                        </div>
                        <div style="display:flex;gap:0.5rem;">
                            <span style="font-size:0.72rem;font-weight:600;
                                         background:rgba(166,27,27,0.08);color:#A61B1B;
                                         border-radius:50px;padding:0.2rem 0.7rem;">
                                {rec.get('category','')}
                            </span>
                            <span style="font-size:0.72rem;font-weight:600;color:{p_color};">
                                {p_label}
                            </span>
                        </div>
                    </div>
                    <p style="font-size:0.88rem;color:#3A3A3A;line-height:1.65;margin:0;">
                        {rec.get('description','')}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown('<hr class="red-divider">', unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════════════════════════
    # SECTION 5 – FULL FINDINGS
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown('<h2 class="section-title">Website Findings Detail</h2>', unsafe_allow_html=True)

    if website_result.get("reachable"):
        with st.expander("View all website check findings", expanded=False):
            for finding in website_result.get("findings", []):
                st.markdown(f"- {finding}")
    else:
        st.markdown(
            "*Website could not be reached — no findings to display.*",
            unsafe_allow_html=True,
        )

    # ══════════════════════════════════════════════════════════════════════════
    # FOOTER
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown(
        """
        <div style="text-align:center;margin-top:3rem;padding-top:1.5rem;
                    border-top:1px solid rgba(13,13,13,0.08);">
            <span style="font-size:0.78rem;color:#8A8A8A;letter-spacing:0.08em;">
                BusinessPulse AI &nbsp;·&nbsp; Know Your Business. Improve with Confidence.
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
