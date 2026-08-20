"""
Sentiment Analysis Module
Uses VADER (primary) and TextBlob (secondary) to analyze customer reviews.
"""

import re
from collections import Counter
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from textblob import TextBlob
import nltk

# Download required NLTK data silently
for pkg in ["punkt", "stopwords", "averaged_perceptron_tagger"]:
    try:
        nltk.download(pkg, quiet=True)
    except Exception:
        pass

POSITIVE_THEMES = [
    "fast", "quick", "friendly", "helpful", "great", "excellent", "amazing",
    "good", "love", "best", "wonderful", "fantastic", "professional", "quality",
    "reliable", "efficient", "responsive", "clean", "easy", "recommend",
    "satisfied", "happy", "perfect", "outstanding", "superb",
]

NEGATIVE_THEMES = [
    "slow", "bad", "terrible", "horrible", "worst", "awful", "poor",
    "rude", "unprofessional", "expensive", "overpriced", "broken",
    "late", "never", "disappointed", "dirty", "difficult", "ignore",
    "refund", "issue", "problem", "complaint", "misleading", "waste",
]


def analyze_sentiment(reviews_text: str) -> dict:
    """
    Analyze customer reviews using VADER sentiment analysis.
    Returns a structured result with scores, percentages, and themes.
    """
    if not reviews_text or not reviews_text.strip():
        return _empty_result()

    # Split reviews by newlines or numbered list patterns
    raw_lines = re.split(r"\n+", reviews_text.strip())
    reviews = []
    for line in raw_lines:
        # Remove leading numbers/bullets
        cleaned = re.sub(r"^[\d\.\-\*\•]\s*", "", line).strip()
        if len(cleaned) > 10:
            reviews.append(cleaned)

    if not reviews:
        return _empty_result()

    analyzer = SentimentIntensityAnalyzer()
    scores = []
    polarities = []

    for review in reviews:
        vs = analyzer.polarity_scores(review)
        scores.append(vs)

        # TextBlob polarity as supplementary signal
        tb = TextBlob(review)
        polarities.append(tb.sentiment.polarity)

    # Classify each review
    positive = [s for s in scores if s["compound"] >= 0.05]
    negative = [s for s in scores if s["compound"] <= -0.05]
    neutral   = [s for s in scores if -0.05 < s["compound"] < 0.05]

    total = len(scores)
    pos_pct = round(len(positive) / total * 100, 1)
    neg_pct = round(len(negative) / total * 100, 1)
    neu_pct = round(100 - pos_pct - neg_pct, 1)

    # Average compound score → sentiment score 0–100
    avg_compound = sum(s["compound"] for s in scores) / total
    sentiment_score = round((avg_compound + 1) / 2 * 100, 1)

    # Overall label
    if avg_compound >= 0.25:
        overall = "Positive"
    elif avg_compound >= 0.05:
        overall = "Mostly Positive"
    elif avg_compound >= -0.05:
        overall = "Neutral"
    elif avg_compound >= -0.25:
        overall = "Mostly Negative"
    else:
        overall = "Negative"

    # Extract themes from all text
    all_words = re.findall(r"\b[a-zA-Z]{4,}\b", reviews_text.lower())
    word_freq = Counter(all_words)

    pos_theme = _find_theme(word_freq, POSITIVE_THEMES, "Friendly service")
    neg_theme = _find_theme(word_freq, NEGATIVE_THEMES, "None identified")

    return {
        "reviews": reviews,
        "total_reviews": total,
        "scores": scores,
        "positive_pct": pos_pct,
        "neutral_pct": neu_pct,
        "negative_pct": neg_pct,
        "sentiment_score": sentiment_score,
        "overall": overall,
        "avg_compound": round(avg_compound, 3),
        "positive_theme": pos_theme,
        "negative_theme": neg_theme,
        "summary": _generate_summary(pos_pct, neg_pct, overall, total),
    }


def _find_theme(word_freq: Counter, theme_list: list, default: str) -> str:
    """Find the most common theme word from a predefined list."""
    found = {w: word_freq.get(w, 0) for w in theme_list}
    best = max(found, key=found.get)
    return best.capitalize() if found[best] > 0 else default


def _generate_summary(pos_pct: float, neg_pct: float, overall: str, total: int) -> str:
    """Generate a human-readable summary of review sentiment."""
    if pos_pct >= 70:
        tone = "overwhelmingly positive"
    elif pos_pct >= 50:
        tone = "generally positive"
    elif neg_pct >= 50:
        tone = "predominantly negative"
    elif neg_pct >= 30:
        tone = "mixed with notable concerns"
    else:
        tone = "largely neutral"

    return (
        f"Analysis of {total} review(s) shows {tone} customer sentiment. "
        f"{pos_pct}% positive, {100 - pos_pct - neg_pct:.1f}% neutral, {neg_pct}% negative. "
        f"Overall sentiment classification: {overall}."
    )


def _empty_result() -> dict:
    return {
        "reviews": [],
        "total_reviews": 0,
        "scores": [],
        "positive_pct": 0.0,
        "neutral_pct": 100.0,
        "negative_pct": 0.0,
        "sentiment_score": 50.0,
        "overall": "Neutral",
        "avg_compound": 0.0,
        "positive_theme": "N/A",
        "negative_theme": "N/A",
        "summary": "No reviews provided for analysis.",
    }
