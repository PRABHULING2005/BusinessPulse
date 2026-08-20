"""
Business Analysis Input Page – BusinessPulse AI
"""

import streamlit as st
from modules.styles import render_logo

CATEGORIES = [
    "Select a category…",
    "Restaurant / Food & Beverage",
    "Retail / E-Commerce",
    "Professional Services (Legal, Finance, Consulting)",
    "Healthcare / Wellness",
    "Technology / Software",
    "Real Estate",
    "Education / Training",
    "Hospitality / Tourism",
    "Construction / Home Services",
    "Beauty / Personal Care",
    "Automotive",
    "Non-Profit / NGO",
    "Manufacturing",
    "Other",
]


def render_analysis():
    render_logo()

    # Back nav
    col_nav, _ = st.columns([1, 5])
    with col_nav:
        if st.button("← Home", key="back_home"):
            st.session_state.page = "landing"
            st.rerun()

    st.markdown(
        """
        <div class="fade-in" style="margin-bottom:2rem;">
            <p class="tagline">Step 1 of 2</p>
            <h1 class="section-title" style="font-size:2.4rem;">Business Analysis</h1>
            <p class="subtitle">Fill in your business details below — our AI will do the rest.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<hr class="thin-divider">', unsafe_allow_html=True)

    # ── Form ─────────────────────────────────────────────────────────────────
    with st.form("analysis_form", clear_on_submit=False):
        col_left, col_right = st.columns(2, gap="large")

        with col_left:
            st.markdown(
                '<div class="glass-card">',
                unsafe_allow_html=True,
            )
            st.markdown("##### 🏢 Business Information")
            business_name = st.text_input(
                "Business Name *",
                placeholder="e.g. The Coffee Collective",
                help="Enter your official business or brand name.",
            )
            website_url = st.text_input(
                "Website URL *",
                placeholder="e.g. https://thecoffeecollective.com",
                help="Enter the full URL including https://",
            )
            category = st.selectbox(
                "Business Category *",
                options=CATEGORIES,
                help="Select the category that best describes your business.",
            )
            st.markdown("</div>", unsafe_allow_html=True)

        with col_right:
            st.markdown(
                '<div class="glass-card">',
                unsafe_allow_html=True,
            )
            st.markdown("##### 💬 Customer Reviews")
            st.markdown(
                '<p style="font-size:0.85rem;color:#6A6A6A;margin-bottom:0.5rem;">'
                "Paste customer reviews below — one per line, or as free text. "
                "The more reviews, the more accurate the sentiment analysis."
                "</p>",
                unsafe_allow_html=True,
            )
            reviews = st.text_area(
                "Customer Reviews",
                height=220,
                placeholder=(
                    "The food was absolutely amazing and the staff were so friendly!\n"
                    "Terrible experience – waited 45 minutes and the order was wrong.\n"
                    "Great value for money, will definitely come back.\n"
                    "Location is convenient but the service is slow.\n"
                    "Best coffee in town, highly recommend!"
                ),
                help="Paste Google/Yelp/TripAdvisor reviews or any customer feedback.",
                label_visibility="collapsed",
            )
            st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Tips
        st.markdown(
            """
            <div style="background:rgba(166,27,27,0.04);border-radius:14px;
                        padding:1rem 1.5rem;margin-bottom:1.5rem;
                        border:1px solid rgba(166,27,27,0.10);">
                <p style="font-size:0.82rem;font-weight:600;color:#A61B1B;margin:0 0 0.4rem 0;">
                    💡 Tips for best results
                </p>
                <ul style="font-size:0.82rem;color:#4A4A4A;margin:0;padding-left:1.2rem;line-height:1.7;">
                    <li>Include the full website URL (with https://)</li>
                    <li>Paste at least 5 reviews for reliable sentiment scoring</li>
                    <li>Reviews can be from any platform: Google, Yelp, TripAdvisor, etc.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

        submitted = st.form_submit_button(
            "🔍  Analyse My Business",
            use_container_width=True,
        )

    # ── Validation & state ────────────────────────────────────────────────────
    if submitted:
        errors = []
        if not business_name.strip():
            errors.append("Business name is required.")
        if not website_url.strip():
            errors.append("Website URL is required.")
        if category == CATEGORIES[0]:
            errors.append("Please select a business category.")

        if errors:
            for e in errors:
                st.error(e)
        else:
            # Store in session state
            st.session_state.business_name = business_name.strip()
            st.session_state.website_url   = website_url.strip()
            st.session_state.category      = category
            st.session_state.reviews       = reviews.strip()
            st.session_state.page          = "processing"
            st.rerun()
