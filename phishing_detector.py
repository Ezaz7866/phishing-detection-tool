import re
import whois
from datetime import datetime

# Take URL input
url = input("Enter a URL to check: ")
print("Checking URL:", url)

# -------- Detection Functions --------

def check_length(url):
    return len(url) > 75

def has_ip(url):
    pattern = r"\d+\.\d+\.\d+\.\d+"
    return re.search(pattern, url) is not None

def has_at_symbol(url):
    return "@" in url

def has_https(url):
    return url.startswith("https://")

def has_fake_brand(url):
    brands = ["paypal", "google", "facebook", "amazon", "microsoft"]
    for brand in brands:
        if brand in url.lower():
            return True
    return False

# ✅ STEP 3: DOMAIN AGE (WHOIS) CHECK
def domain_age(url):
    try:
        domain = url.replace("http://", "").replace("https://", "").split("/")[0]
        w = whois.whois(domain)
        creation_date = w.creation_date

        if isinstance(creation_date, list):
            creation_date = creation_date[0]

        age_days = (datetime.now() - creation_date).days
        return age_days
    except:
        return -1   # WHOIS lookup failed

# -------- Risk Scoring --------

score = 0

if check_length(url):
    score += 1

if has_ip(url):
    score += 2      # IP-based URLs are very risky

if has_at_symbol(url):
    score += 2      # '@' is HIGH risk

if not has_https(url):
    score += 1

if has_fake_brand(url):
    score += 1

# ✅ STEP 3: APPLY DOMAIN AGE TO SCORE
age = domain_age(url)

if age != -1:
    print("Domain age:", age, "days")
    if age < 180:        # less than 6 months
        score += 2
    elif age < 365:      # less than 1 year
        score += 1
else:
    print("Domain age: Unknown (Suspicious)")
    score += 2

# -------- Final Decision --------
print("\nRisk Score:", score)

if score >= 4:
    print("⚠️ WARNING: This URL is likely PHISHING!")
elif score >= 2:
    print("⚠️ Suspicious URL. Be careful.")
else:
    print("✅ This URL looks SAFE.")