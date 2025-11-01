# # url_analysis.py
# import tldextract
# import re

# def is_suspicious_url(url):
#     ext = tldextract.extract(url)
    
#     # Example 1: Too many subdomains (like login.security.paypal.update.com)
#     if len(ext.subdomain.split('.')) > 2:
#         return True

#     # Example 2: Use of HTTP instead of HTTPS
#     if url.startswith("http://"):
#         return True

#     # Example 3: Misspelled brand names (basic check)
#     known_brands = ["google", "facebook", "amazon", "paypal", "microsoft"]
#     for brand in known_brands:
#         if brand in ext.domain.lower():
#             # Check if domain looks like fake variant (like go0gle, faceb00k)
#             if re.search(r'0|1|3|5|\$', ext.domain):  # numbers/symbols instead of letters
#                 return True

#     # Example 4: Suspicious keywords in URL
#     if any(word in url.lower() for word in ["login", "verify", "update", "secure", "account"]):
#         return True

#     return False


# backend/app/url_analysis.py
import tldextract
import re
from urllib.parse import urlparse

def check_url(url):
    findings = []
    score = 0

    ext = tldextract.extract(url)
    domain = ext.domain
    subdomain = ext.subdomain
    suffix = ext.suffix
    full_domain = f"{ext.subdomain + '.' if ext.subdomain else ''}{domain}.{suffix}"

    # 1️⃣ Use of HTTP instead of HTTPS
    if url.startswith("http://"):
        findings.append("URL uses HTTP instead of HTTPS.")
        score += 15

    # 2️⃣ Too many subdomains
    if len(subdomain.split('.')) > 2:
        findings.append("Too many subdomains detected (possible redirection or masking).")
        score += 10

    # 3️⃣ Domain contains numbers or special characters (like go0gle, paypa1)
    if re.search(r'[0-9$@!]', domain):
        findings.append("Suspicious characters or digits in domain name (e.g., 'go0gle').")
        score += 20

    # 4️⃣ Use of misleading brand names
    known_brands = ["google", "facebook", "amazon", "paypal", "microsoft", "instagram", "apple", "bank"]
    for brand in known_brands:
        if brand in domain.lower() and not domain.lower() == brand:
            findings.append(f"Possible fake brand imitation detected ({brand}).")
            score += 25

    # 5️⃣ Suspicious keywords in URL
    phishing_keywords = ["login", "verify", "update", "account", "secure", "banking", "signin", "password", "free", "bonus"]
    if any(word in url.lower() for word in phishing_keywords):
        findings.append("Contains phishing-related keywords in URL.")
        score += 20

    # 6️⃣ IP address instead of domain
    if re.match(r"^https?:\/\/(\d{1,3}\.){3}\d{1,3}", url):
        findings.append("IP address used instead of domain name.")
        score += 30

    # 7️⃣ Unusually long URL
    if len(url) > 75:
        findings.append("URL length is unusually long.")
        score += 10

    # 8️⃣ Check for multiple ‘@’ or ‘//’ which can obscure real domain
    if url.count('@') > 0 or url.count('//') > 2:
        findings.append("URL may contain obfuscation (multiple '@' or '//').")
        score += 10

    # 🟢 Assign final status
    if score >= 50:
        status = "Phishing"
    elif 25 <= score < 50:
        status = "Suspicious"
    else:
        status = "Safe"

    return {
        "url": url,
        "domain": full_domain,
        "score": score,
        "status": status,
        "findings": findings
    }
