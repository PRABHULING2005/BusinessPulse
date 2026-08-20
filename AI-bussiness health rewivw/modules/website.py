"""
Website Analysis Module
Performs real HTTP inspection of a provided URL and scores website health.
"""

import requests
from bs4 import BeautifulSoup
import re
from urllib.parse import urljoin, urlparse


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}

TIMEOUT = 10


def analyze_website(url: str) -> dict:
    """
    Fetch a website and run a series of health checks.
    Returns a structured dict with individual check results and an overall score.
    """
    result = {
        "url": url,
        "reachable": False,
        "error": None,
        "checks": {},
        "score": 0,
        "max_score": 100,
        "findings": [],
    }

    # Normalise URL
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
        result["url"] = url

    try:
        response = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
        response.raise_for_status()
        result["reachable"] = True
        final_url = response.url
        html = response.text
        soup = BeautifulSoup(html, "lxml")
    except requests.exceptions.SSLError:
        # Try HTTP fallback
        try:
            http_url = url.replace("https://", "http://")
            response = requests.get(http_url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            response.raise_for_status()
            result["reachable"] = True
            final_url = response.url
            html = response.text
            soup = BeautifulSoup(html, "lxml")
        except Exception as e:
            result["error"] = str(e)
            result["checks"] = _empty_checks()
            return result
    except Exception as e:
        result["error"] = str(e)
        result["checks"] = _empty_checks()
        return result

    checks = {}

    # ── 1. HTTPS (10 pts) ──────────────────────────────────────────────────────
    https_ok = final_url.startswith("https://")
    checks["HTTPS Enabled"] = {
        "passed": https_ok,
        "weight": 10,
        "detail": "Site served over HTTPS" if https_ok else "Site not using HTTPS – security risk",
    }

    # ── 2. Page Title (10 pts) ────────────────────────────────────────────────
    title_tag = soup.find("title")
    title_text = title_tag.get_text(strip=True) if title_tag else ""
    title_ok = bool(title_text) and 10 <= len(title_text) <= 70
    checks["Page Title"] = {
        "passed": title_ok,
        "weight": 10,
        "detail": f"Title: \"{title_text[:60]}\"" if title_text else "No <title> tag found",
    }

    # ── 3. Meta Description (10 pts) ──────────────────────────────────────────
    meta_desc = soup.find("meta", attrs={"name": re.compile(r"^description$", re.I)})
    desc_content = meta_desc.get("content", "").strip() if meta_desc else ""
    desc_ok = bool(desc_content) and 50 <= len(desc_content) <= 160
    checks["Meta Description"] = {
        "passed": desc_ok,
        "weight": 10,
        "detail": f"Length {len(desc_content)} chars" if desc_content else "Missing meta description",
    }

    # ── 4. Mobile Viewport (10 pts) ───────────────────────────────────────────
    viewport = soup.find("meta", attrs={"name": re.compile(r"^viewport$", re.I)})
    viewport_ok = viewport is not None
    checks["Mobile Viewport"] = {
        "passed": viewport_ok,
        "weight": 10,
        "detail": "Viewport meta tag present" if viewport_ok else "Missing viewport meta tag – poor mobile experience",
    }

    # ── 5. H1 Heading (10 pts) ────────────────────────────────────────────────
    h1_tags = soup.find_all("h1")
    h1_ok = len(h1_tags) == 1
    checks["H1 Heading"] = {
        "passed": h1_ok,
        "weight": 10,
        "detail": f"{len(h1_tags)} H1 tag(s) found" + (" – perfect" if h1_ok else " (should be exactly 1)"),
    }

    # ── 6. Image ALT Tags (10 pts) ────────────────────────────────────────────
    images = soup.find_all("img")
    missing_alt = [img for img in images if not img.get("alt", "").strip()]
    alt_ok = len(images) == 0 or len(missing_alt) == 0
    checks["Image ALT Tags"] = {
        "passed": alt_ok,
        "weight": 10,
        "detail": (
            "All images have ALT text" if alt_ok
            else f"{len(missing_alt)}/{len(images)} images missing ALT text"
        ),
    }

    # ── 7. Contact Email (10 pts) ─────────────────────────────────────────────
    email_pattern = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")
    email_found = bool(email_pattern.search(html))
    checks["Contact Email"] = {
        "passed": email_found,
        "weight": 10,
        "detail": "Email address detected on page" if email_found else "No contact email found",
    }

    # ── 8. Phone Number (10 pts) ──────────────────────────────────────────────
    phone_pattern = re.compile(
        r"(\+?\d[\d\s\-().]{7,}\d)"
    )
    phone_found = bool(phone_pattern.search(html))
    checks["Phone Number"] = {
        "passed": phone_found,
        "weight": 10,
        "detail": "Phone number detected" if phone_found else "No phone number found on page",
    }

    # ── 9. Broken Images (10 pts) ─────────────────────────────────────────────
    broken = 0
    for img in images[:10]:  # limit to first 10 for speed
        src = img.get("src", "")
        if src.startswith("data:"):
            continue
        img_url = urljoin(final_url, src)
        try:
            r = requests.head(img_url, headers=HEADERS, timeout=5, allow_redirects=True)
            if r.status_code >= 400:
                broken += 1
        except Exception:
            broken += 1
    broken_ok = broken == 0
    checks["Broken Images"] = {
        "passed": broken_ok,
        "weight": 10,
        "detail": "No broken images detected" if broken_ok else f"{broken} broken image(s) found",
    }

    # ── 10. Basic SEO (10 pts) ────────────────────────────────────────────────
    canonical = soup.find("link", attrs={"rel": "canonical"})
    og_title = soup.find("meta", attrs={"property": "og:title"})
    seo_ok = canonical is not None or og_title is not None
    checks["Basic SEO Tags"] = {
        "passed": seo_ok,
        "weight": 10,
        "detail": "Canonical or OG tags present" if seo_ok else "Missing canonical/OG meta tags",
    }

    # ── Calculate Score ────────────────────────────────────────────────────────
    total_score = sum(c["weight"] for c in checks.values() if c["passed"])

    # ── Findings ──────────────────────────────────────────────────────────────
    findings = []
    for name, data in checks.items():
        status = "✅" if data["passed"] else "❌"
        findings.append(f"{status} **{name}**: {data['detail']}")

    result.update({
        "checks": checks,
        "score": total_score,
        "findings": findings,
        "title": title_text,
        "description": desc_content,
    })
    return result


def _empty_checks() -> dict:
    """Return a dictionary of failed checks when website is unreachable."""
    names = [
        "HTTPS Enabled", "Page Title", "Meta Description", "Mobile Viewport",
        "H1 Heading", "Image ALT Tags", "Contact Email", "Phone Number",
        "Broken Images", "Basic SEO Tags",
    ]
    return {
        name: {"passed": False, "weight": 10, "detail": "Could not reach website"}
        for name in names
    }
