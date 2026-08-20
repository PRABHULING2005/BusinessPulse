# BusinessPulse AI

> **Know Your Business. Improve with Confidence.**

An AI-powered Business Health Review platform built with Python and Streamlit.

---

## Project Overview

BusinessPulse AI is a production-quality SaaS MVP that analyzes a company's online presence and delivers a comprehensive **Business Health Report** in under 60 seconds. It inspects your website in real-time, applies NLP to customer reviews, and generates prioritized, actionable recommendations — all wrapped in a premium editorial UI.

No external API keys. No subscriptions. Just run it locally and get instant results.

---

## Features

| Feature | Description |
|---|---|
| 🌐 Website Analysis | Live HTTP inspection of 10 health checks |
| 🔒 HTTPS Check | Verifies SSL/TLS encryption |
| 🔍 SEO Metadata | Checks title, meta description, canonical tags |
| 📱 Mobile Viewport | Detects mobile-friendly viewport tag |
| 📧 Contact Info | Finds email address and phone numbers |
| 🖼️ Image ALT Tags | Flags images with missing accessibility text |
| 💬 Sentiment Analysis | VADER + TextBlob NLP on customer reviews |
| 🤖 Recommendations | 3 context-aware, prioritized action items |
| 📊 Dashboard | Interactive Plotly gauges, donut charts, bar charts |
| 📄 PDF Report | Downloadable professional report via FPDF2 |

---

## Architecture

```
businesspulse-ai/
├── app.py                  ← Main entry point, session-state router
├── requirements.txt        ← Python dependencies
│
├── modules/
│   ├── styles.py           ← Design system, CSS injection
│   ├── website.py          ← HTTP website scanner (10 checks, scored /100)
│   ├── sentiment.py        ← VADER + TextBlob NLP engine
│   ├── recommendation.py   ← Context-aware recommendation engine
│   ├── report.py           ← FPDF2 PDF report generator
│   └── utils.py            ← Scoring, labels, formatting helpers
│
└── pages/
    ├── landing.py          ← Hero page with how-it-works
    ├── analysis.py         ← Business input form
    ├── processing.py       ← Animated loading + real analysis runner
    ├── results.py          ← Full analytics dashboard
    └── about.py            ← Project overview page
```

### Navigation Flow

```
Landing Page → Analysis Form → Processing Screen → Results Dashboard
                                                         ↕
                                                    About Page (from any nav)
```

---

## Machine Learning Used

### 1. VADER Sentiment Analysis
VADER (Valence Aware Dictionary and sEntiment Reasoner) is the primary NLP engine. It was designed specifically for social media and short-form text — handling slang, emojis, capitalization, and punctuation emphasis without training data.

- **Compound score:** −1.0 (most negative) → +1.0 (most positive)
- **Classification:** ≥0.05 = Positive, ≤−0.05 = Negative, else Neutral

### 2. TextBlob Pattern Analysis
TextBlob provides supplementary polarity scores (−1 to +1) and enables theme detection via word frequency analysis across a curated vocabulary of positive and negative business-relevant terms.

---

## Installation

### Prerequisites
- Python 3.9+ installed
- pip package manager

### Steps

```bash
# 1. Clone or download the project
cd "AI-bussiness health rewivw"

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download NLTK data (one-time, auto-handled by app)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

# 5. Run the application
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

---

## Usage

1. **Landing Page** — Click "Start Analysis" to begin
2. **Analysis Form** — Enter:
   - Business Name
   - Website URL (with or without https://)
   - Business Category (dropdown)
   - Customer Reviews (paste from Google, Yelp, etc.)
3. **Processing Screen** — Watch the AI work through each step
4. **Results Dashboard** — Explore your:
   - Business Health Score (0–100)
   - Website health breakdown with 10 checks
   - Sentiment pie chart and scores
   - 3 AI-generated recommendations
5. **Download PDF** — Click the Download button for a professional report

---

## Scoring Logic

```
Business Health Score = (Website Score × 0.60) + (Sentiment Score × 0.40)
```

| Score Range | Rating |
|---|---|
| 80–100 | Excellent |
| 60–79 | Good |
| 40–59 | Average |
| 0–39 | Poor |

**Website Score (0–100):** Each of the 10 website checks is worth 10 points.

**Sentiment Score (0–100):** Derived from average VADER compound score: `((compound + 1) / 2) × 100`

---

## Future Scope

- 🗺️ Google Maps / Places API integration for automatic review fetching
- 📈 Industry benchmarking (compare vs. category average)
- 🔄 Scheduled re-analysis and score history tracking
- 🤖 LLM-powered (GPT/Gemini) deeper recommendation narratives
- 📧 Email delivery of PDF reports
- 🌍 Multi-language sentiment (Spanish, French, Arabic, etc.)
- 🏢 White-label SaaS version with user accounts

---

## License

MIT License — free to use, modify, and distribute.

---

*Built with Python · Streamlit · VADER NLP · TextBlob · Plotly · FPDF2*
