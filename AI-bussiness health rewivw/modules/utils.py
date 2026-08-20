"""
Utility helpers shared across the BusinessPulse AI application.
"""

import re


def compute_overall_score(website_score: float, sentiment_score: float) -> float:
    """
    Combine website and sentiment scores into a single Business Health Score (0–100).
    Weights: 60% website, 40% sentiment.
    """
    return round(website_score * 0.60 + sentiment_score * 0.40, 1)


def get_health_label(score: float) -> str:
    """Return a qualitative label based on the numeric score."""
    if score >= 80:
        return "Excellent"
    elif score >= 60:
        return "Good"
    elif score >= 40:
        return "Average"
    else:
        return "Poor"


def get_health_color(score: float) -> str:
    """Return a CSS hex color based on score range."""
    if score >= 80:
        return "#22863a"
    elif score >= 60:
        return "#e36209"
    elif score >= 40:
        return "#b08800"
    else:
        return "#A61B1B"


def sanitize_url(url: str) -> str:
    """Ensure URL has a scheme."""
    url = url.strip()
    if url and not url.startswith(("http://", "https://")):
        url = "https://" + url
    return url


def truncate(text: str, max_len: int = 80) -> str:
    """Truncate text for display."""
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."


def priority_label(p: int) -> str:
    return {1: "🔴 High", 2: "🟡 Medium", 3: "🟢 Low"}.get(p, "Low")
