"""
Recommendation Engine
Generates exactly 3 context-aware recommendations based on website + sentiment analysis.
"""

from typing import Optional


def generate_recommendations(website_result: dict, sentiment_result: dict) -> list[dict]:
    """
    Produce 3 prioritized, actionable recommendations.
    Each item: {title, description, priority, icon, category}
    """
    candidates = []

    checks = website_result.get("checks", {})
    pos_pct = sentiment_result.get("positive_pct", 50)
    neg_pct = sentiment_result.get("negative_pct", 0)
    neg_theme = sentiment_result.get("negative_theme", "")
    pos_theme = sentiment_result.get("positive_theme", "")
    overall_sentiment = sentiment_result.get("overall", "Neutral")
    website_score = website_result.get("score", 50)

    def check_failed(name: str) -> bool:
        return not checks.get(name, {}).get("passed", True)

    # ── Website-derived candidates ─────────────────────────────────────────────
    if check_failed("HTTPS Enabled"):
        candidates.append({
            "title": "Enable HTTPS / SSL Certificate",
            "description": (
                "Your website is not served over HTTPS. Install an SSL certificate immediately — "
                "browsers flag HTTP sites as 'Not Secure', damaging customer trust and SEO rankings."
            ),
            "priority": 1,
            "icon": "🔒",
            "category": "Security",
        })

    if check_failed("Meta Description"):
        candidates.append({
            "title": "Add a Compelling Meta Description",
            "description": (
                "Your site lacks a meta description (50–160 characters). "
                "This directly impacts click-through rates from search engines and is a quick SEO win."
            ),
            "priority": 2,
            "icon": "🔍",
            "category": "SEO",
        })

    if check_failed("Page Title"):
        candidates.append({
            "title": "Optimize Your Page Title Tag",
            "description": (
                "Your page title is missing or poorly optimized. "
                "A descriptive 10–70 character title improves SEO visibility and user comprehension."
            ),
            "priority": 2,
            "icon": "📝",
            "category": "SEO",
        })

    if check_failed("Mobile Viewport"):
        candidates.append({
            "title": "Add Mobile Viewport Meta Tag",
            "description": (
                "Your site is missing the viewport meta tag. Over 60% of web traffic is mobile. "
                "Without this tag, your site will appear zoomed-out on smartphones."
            ),
            "priority": 1,
            "icon": "📱",
            "category": "Mobile",
        })

    if check_failed("Contact Email") and check_failed("Phone Number"):
        candidates.append({
            "title": "Add Visible Contact Information",
            "description": (
                "No email or phone number is visible on your website. "
                "Customers need a clear way to reach you — add contact details to the header or footer."
            ),
            "priority": 2,
            "icon": "📞",
            "category": "Trust",
        })
    elif check_failed("Contact Email"):
        candidates.append({
            "title": "Display a Contact Email Address",
            "description": (
                "No email address found on your site. Adding a professional contact email "
                "builds credibility and makes it easy for customers to reach you."
            ),
            "priority": 3,
            "icon": "📧",
            "category": "Trust",
        })
    elif check_failed("Phone Number"):
        candidates.append({
            "title": "Add a Phone Number for Customer Trust",
            "description": (
                "Your website has no visible phone number. "
                "Displaying a phone number significantly increases conversions for local businesses."
            ),
            "priority": 3,
            "icon": "☎️",
            "category": "Trust",
        })

    if check_failed("H1 Heading"):
        candidates.append({
            "title": "Fix Your Page's H1 Heading Structure",
            "description": (
                "Your page either has no H1 tag or multiple H1 tags. "
                "Use exactly one clear H1 per page — it signals the main topic to search engines."
            ),
            "priority": 2,
            "icon": "🏷️",
            "category": "SEO",
        })

    if check_failed("Image ALT Tags"):
        candidates.append({
            "title": "Add ALT Text to All Images",
            "description": (
                "Some images are missing descriptive ALT attributes. "
                "ALT text improves accessibility for screen readers and helps images rank in Google Image Search."
            ),
            "priority": 3,
            "icon": "🖼️",
            "category": "Accessibility",
        })

    if check_failed("Basic SEO Tags"):
        candidates.append({
            "title": "Implement Open Graph & Canonical Tags",
            "description": (
                "Your site lacks canonical URL tags and Open Graph meta tags. "
                "These improve how your content appears when shared on social media and prevent duplicate content issues."
            ),
            "priority": 3,
            "icon": "🔗",
            "category": "SEO",
        })

    # ── Sentiment-derived candidates ──────────────────────────────────────────
    if neg_pct >= 30:
        candidates.append({
            "title": f"Address Customer Complaints ({neg_theme})",
            "description": (
                f"{neg_pct:.0f}% of your reviews are negative — the most common complaint theme is '{neg_theme}'. "
                "Create a dedicated customer support process and respond publicly to all negative reviews within 24 hours."
            ),
            "priority": 1,
            "icon": "⭐",
            "category": "Customer Experience",
        })

    if pos_pct >= 60 and overall_sentiment in ("Positive", "Mostly Positive"):
        candidates.append({
            "title": "Leverage Positive Reviews as Social Proof",
            "description": (
                f"{pos_pct:.0f}% of reviews are positive ({pos_theme} is a standout quality). "
                "Display 3–5 star testimonials prominently on your homepage to build trust with new visitors."
            ),
            "priority": 3,
            "icon": "💬",
            "category": "Marketing",
        })

    if website_score < 50:
        candidates.append({
            "title": "Prioritize a Technical Website Audit",
            "description": (
                f"Your website health score is {website_score}/100 — below acceptable thresholds. "
                "Engage a web developer to fix critical technical issues before investing in marketing."
            ),
            "priority": 1,
            "icon": "🛠️",
            "category": "Technical",
        })

    if neg_pct < 20 and website_score >= 70:
        candidates.append({
            "title": "Invest in Content Marketing & SEO Growth",
            "description": (
                "Your technical foundation and customer sentiment are both strong. "
                "Now is the right time to scale growth through blog content, keyword targeting, and backlink building."
            ),
            "priority": 3,
            "icon": "📈",
            "category": "Growth",
        })

    # Fallback generic recommendations
    if len(candidates) < 3:
        candidates.append({
            "title": "Create a Clear Call-to-Action (CTA)",
            "description": (
                "Ensure every key page has a prominent, action-oriented button (e.g., 'Get a Free Quote', 'Book Now'). "
                "A strong CTA directly increases lead conversion rates."
            ),
            "priority": 2,
            "icon": "🎯",
            "category": "Conversion",
        })

    if len(candidates) < 3:
        candidates.append({
            "title": "Set Up Google Business Profile",
            "description": (
                "Claim and optimize your Google Business Profile (formerly Google My Business). "
                "This is the single most impactful free action for local business visibility."
            ),
            "priority": 2,
            "icon": "📍",
            "category": "Local SEO",
        })

    if len(candidates) < 3:
        candidates.append({
            "title": "Implement Website Analytics Tracking",
            "description": (
                "Install Google Analytics 4 or Plausible Analytics to understand visitor behavior. "
                "Data-driven decisions consistently outperform guesswork in improving conversion rates."
            ),
            "priority": 3,
            "icon": "📊",
            "category": "Analytics",
        })

    # Sort by priority and return exactly 3
    candidates.sort(key=lambda x: x["priority"])
    return candidates[:3]
