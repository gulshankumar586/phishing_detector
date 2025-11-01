# # content_analysis.py
# import requests
# from bs4 import BeautifulSoup

# def analyze_content(url):
#     try:
#         response = requests.get(url, timeout=5)
#         soup = BeautifulSoup(response.text, 'html.parser')

#         findings = []

#         # Look for forms that may ask for sensitive data
#         forms = soup.find_all('form')
#         for form in forms:
#             inputs = form.find_all('input')
#             for i in inputs:
#                 if 'password' in i.get('type', '').lower():
#                     findings.append("Form asking for password detected.")

#         # Check for suspicious text phrases
#         suspicious_words = ["verify your account", "login now", "urgent", "click here", "confirm your password"]
#         page_text = soup.get_text().lower()

#         for word in suspicious_words:
#             if word in page_text:
#                 findings.append(f"Suspicious phrase detected: '{word}'")

#         if not findings:
#             findings.append("No suspicious content found.")

#         return findings
    
#     except requests.exceptions.RequestException:
#         return ["Unable to fetch website content. Site might be down or blocking requests."]


# backend/app/content_analysis.py
import requests
from bs4 import BeautifulSoup

def analyze_content(url):
    findings = []

    try:
        response = requests.get(url, timeout=6, headers={'User-Agent': 'Mozilla/5.0'})
        html = response.text.lower()
        soup = BeautifulSoup(html, 'html.parser')

        # 1️⃣ Detect password or login fields
        forms = soup.find_all('form')
        for form in forms:
            inputs = form.find_all('input')
            for i in inputs:
                input_type = i.get('type', '').lower()
                if 'password' in input_type:
                    findings.append("Form field asking for password detected.")
                elif 'email' in input_type:
                    findings.append("Form requesting email detected.")
                elif 'credit' in input_type or 'card' in input_type:
                    findings.append("Form requesting credit card details detected.")

        # 2️⃣ Suspicious phrases often found in phishing sites
        phishing_phrases = [
            "verify your account",
            "login now",
            "urgent action required",
            "click here to update",
            "your account will be suspended",
            "confirm your password",
            "security alert",
            "unauthorized login attempt"
        ]

        for phrase in phishing_phrases:
            if phrase in html:
                findings.append(f"Suspicious phrase detected: '{phrase}'")

        # 3️⃣ Inline scripts that redirect users or steal data
        if "window.location" in html or "document.location" in html:
            findings.append("JavaScript redirection detected.")
        if "fetch(" in html or "XMLHttpRequest" in html:
            findings.append("Suspicious script for data transfer found.")

        if not findings:
            findings.append("No suspicious content detected on page.")

    except requests.exceptions.RequestException:
        findings.append("Unable to fetch content (site may be down or blocked).")

        

    return findings
    
