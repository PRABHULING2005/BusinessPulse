"""
PDF Report Generation Module
Generates a professional downloadable PDF business health report.
"""

import io
from fpdf import FPDF
from datetime import datetime


class BusinessPulsePDF(FPDF):
    """Custom PDF class with header/footer branding."""

    def __init__(self, business_name: str):
        super().__init__()
        self.business_name = business_name
        self.set_auto_page_break(auto=True, margin=20)

    def header(self):
        # Deep Red bar at top
        self.set_fill_color(166, 27, 27)
        self.rect(0, 0, 210, 16, "F")
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 4)
        self.cell(0, 8, "BusinessPulse AI  |  Business Health Report", align="L")
        self.set_xy(10, 4)
        self.cell(0, 8, datetime.now().strftime("%d %B %Y"), align="R")
        self.ln(18)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()} | BusinessPulse AI – Know Your Business. Improve with Confidence.", align="C")

    def section_title(self, title: str):
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(166, 27, 27)
        self.set_fill_color(248, 244, 236)
        self.cell(0, 10, title, ln=True, fill=True)
        self.set_draw_color(166, 27, 27)
        self.set_line_width(0.5)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)
        self.set_text_color(0, 0, 0)

    def body_text(self, text: str, indent: int = 0):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(30, 30, 30)
        self.set_x(10 + indent)
        self.multi_cell(0, 6, text)
        self.ln(1)

    def score_row(self, label: str, score: float, max_score: float = 100):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(0, 0, 0)
        self.cell(100, 8, label)
        # Draw progress bar
        bar_x = 115
        bar_y = self.get_y() + 2
        bar_w = 70
        bar_h = 4
        pct = min(score / max_score, 1.0)

        # Background
        self.set_fill_color(220, 220, 220)
        self.rect(bar_x, bar_y, bar_w, bar_h, "F")
        # Fill
        if pct >= 0.7:
            self.set_fill_color(34, 139, 34)
        elif pct >= 0.4:
            self.set_fill_color(255, 165, 0)
        else:
            self.set_fill_color(166, 27, 27)
        self.rect(bar_x, bar_y, bar_w * pct, bar_h, "F")
        # Score text
        self.set_xy(188, self.get_y())
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(166, 27, 27)
        self.cell(20, 8, f"{score:.0f}/100", align="R")
        self.ln(10)
        self.set_text_color(0, 0, 0)

    def check_row(self, name: str, passed: bool, detail: str):
        icon = "PASS" if passed else "FAIL"
        if passed:
            self.set_text_color(34, 139, 34)
        else:
            self.set_text_color(166, 27, 27)
        self.set_font("Helvetica", "B", 9)
        self.cell(20, 6, icon)
        self.set_text_color(0, 0, 0)
        self.set_font("Helvetica", "B", 9)
        self.cell(60, 6, name)
        self.set_font("Helvetica", "", 9)
        self.set_text_color(80, 80, 80)
        self.multi_cell(0, 6, detail)
        self.set_text_color(0, 0, 0)


def generate_pdf_report(
    business_name: str,
    website_url: str,
    business_category: str,
    website_result: dict,
    sentiment_result: dict,
    recommendations: list,
    overall_score: float,
    health_label: str,
) -> bytes:
    """
    Build and return the PDF report as bytes.
    """
    pdf = BusinessPulsePDF(business_name)
    pdf.add_page()

    # ── Cover Section ──────────────────────────────────────────────────────────
    pdf.set_fill_color(248, 244, 236)
    pdf.rect(10, pdf.get_y(), 190, 40, "F")
    pdf.set_font("Helvetica", "B", 22)
    pdf.set_text_color(166, 27, 27)
    pdf.set_xy(10, pdf.get_y() + 4)
    pdf.cell(0, 10, "BUSINESS HEALTH REPORT", align="C", ln=True)
    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, business_name, align="C", ln=True)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"Category: {business_category}  |  Website: {website_url}", align="C", ln=True)
    pdf.ln(10)

    # ── Overall Score ──────────────────────────────────────────────────────────
    pdf.section_title("Overall Business Health Score")
    pdf.set_font("Helvetica", "B", 36)
    pdf.set_text_color(166, 27, 27)
    pdf.cell(0, 16, f"{overall_score:.0f} / 100", align="C", ln=True)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 8, f"Rating: {health_label}", align="C", ln=True)
    pdf.ln(4)

    # Score breakdown
    pdf.score_row("Website Health Score", website_result.get("score", 0))
    pdf.score_row("Customer Sentiment Score", sentiment_result.get("sentiment_score", 50))
    pdf.ln(6)

    # ── Website Analysis ───────────────────────────────────────────────────────
    pdf.section_title("Website Analysis")
    if not website_result.get("reachable", False):
        pdf.body_text(f"⚠ Website could not be reached: {website_result.get('error', 'Unknown error')}")
    else:
        pdf.body_text(f"Analysed URL: {website_result.get('url', website_url)}")
        pdf.body_text(f"Website Health Score: {website_result.get('score', 0)}/100")
        pdf.ln(2)
        checks = website_result.get("checks", {})
        for name, data in checks.items():
            pdf.check_row(name, data["passed"], data["detail"])
        pdf.ln(4)

    # ── Sentiment Analysis ─────────────────────────────────────────────────────
    pdf.section_title("Customer Sentiment Analysis")
    total_r = sentiment_result.get("total_reviews", 0)
    if total_r == 0:
        pdf.body_text("No customer reviews were provided for analysis.")
    else:
        pdf.body_text(f"Reviews Analysed: {total_r}")
        pdf.body_text(f"Overall Sentiment: {sentiment_result.get('overall', 'N/A')}")
        pdf.body_text(f"Sentiment Score: {sentiment_result.get('sentiment_score', 0):.1f}/100")
        pdf.ln(2)
        pdf.score_row("Positive Reviews", sentiment_result.get("positive_pct", 0))
        pdf.score_row("Neutral Reviews", sentiment_result.get("neutral_pct", 0))
        pdf.score_row("Negative Reviews", sentiment_result.get("negative_pct", 0))
        pdf.ln(2)
        pdf.body_text(f"Top Positive Theme: {sentiment_result.get('positive_theme', 'N/A')}")
        pdf.body_text(f"Top Complaint Theme: {sentiment_result.get('negative_theme', 'N/A')}")
        pdf.ln(2)
        pdf.body_text(sentiment_result.get("summary", ""))
    pdf.ln(4)

    # ── Recommendations ────────────────────────────────────────────────────────
    pdf.section_title("Top 3 Recommendations")
    for i, rec in enumerate(recommendations, 1):
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(166, 27, 27)
        pdf.cell(0, 8, f"{i}. {rec['title']}", ln=True)
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(40, 40, 40)
        pdf.set_x(14)
        pdf.multi_cell(0, 6, rec["description"])
        pdf.set_text_color(100, 100, 100)
        pdf.set_font("Helvetica", "I", 9)
        pdf.cell(0, 6, f"   Category: {rec.get('category', '')}  |  Priority: {'High' if rec.get('priority', 3) == 1 else 'Medium' if rec.get('priority', 3) == 2 else 'Low'}", ln=True)
        pdf.ln(3)

    # ── Disclaimer ─────────────────────────────────────────────────────────────
    pdf.ln(4)
    pdf.set_font("Helvetica", "I", 8)
    pdf.set_text_color(150, 150, 150)
    pdf.multi_cell(
        0, 5,
        "This report was generated automatically by BusinessPulse AI and is intended for informational purposes. "
        "Scores are based on automated analysis and should be used as a guide, not a definitive audit."
    )

    # Return as bytes
    return bytes(pdf.output())
