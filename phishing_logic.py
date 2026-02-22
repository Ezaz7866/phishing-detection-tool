# ===== REQUIRED IMPORTS =====
import re
import whois
from datetime import datetime
from urllib.parse import urlparse

# ===== DOMAIN EXTRACTOR =====
def get_domain(url):
    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain


# ===== MAIN CHECK FUNCTION =====
def check_url(url):
    score = 0

    # ---- helper checks ----
    def has_ip(url):
        return re.search(r"\d+\.\d+\.\d+\.\d+", url) is not None

    def has_at(url):
        return "@" in url

    def has_https(url):
        return url.startswith("https://")

    def fake_brand(url):
        brands = {
            "google": ["google.com"],
            "paypal": ["paypal.com"],
            "facebook": ["facebook.com"],
            "amazon": ["amazon.com"],
            "microsoft": ["microsoft.com"]
        }

        domain = get_domain(url)

        for brand, legit_domains in brands.items():
            if brand in domain and domain not in legit_domains:
                return True
        return False

    def domain_age(url):
        try:
            domain = get_domain(url)
            w = whois.whois(domain)
            cd = w.creation_date
            if isinstance(cd, list):
                cd = cd[0]
            return (datetime.now() - cd).days
        except:
            return -1

    # =========================
    # ---- Risk scoring ----
    # =========================

    domain = get_domain(url)

    trusted_domains = [
        "google.com",
        "paypal.com",
        "facebook.com",
        "amazon.com",
        "microsoft.com"
    ]

    is_trusted = domain in trusted_domains

    if has_ip(url):
        score += 2

    if has_at(url):
        score += 2

    if not has_https(url):
        score += 1

    if fake_brand(url):
        score += 1

    age = domain_age(url)

    if not is_trusted:
        if age == -1:
            score += 2
        elif age < 180:
            score += 2
        elif age < 365:
            score += 1

    # =========================
    # ---- Final verdict ----
    # =========================

    if score >= 4:
        verdict = "PHISHING"
    elif score >= 2:
        verdict = "SUSPICIOUS"
    else:
        verdict = "SAFE"

    return score, verdict