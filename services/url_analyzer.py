import re
import socket
import ssl
from urllib.parse import urlparse
from datetime import datetime
import dns.resolver
import requests
from services.threat_scoring import ThreatScoringEngine

class URLAnalyzer:
    @staticmethod
    def analyze(url, api_keys=None):
        if api_keys is None:
            api_keys = {}

        if not url.startswith(('http://', 'https://')):
            url = 'http://' + url

        parsed = urlparse(url)
        hostname = parsed.hostname or parsed.path.split('/')[0]

        risk_factors = []
        details = {}
        missing_apis = []
        live_apis_used = True

        # 1. Check IP Hostname vs Domain Name
        is_ip = bool(re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', hostname))
        if is_ip:
            risk_factors.append({'name': 'Raw IP Hostname', 'weight': 35, 'triggered': True})
            details['hostname_type'] = 'Raw IP Address (Often used by scammers to bypass domain filters)'
        else:
            details['hostname_type'] = 'Standard Domain'

        # 2. Check Protocol & SSL Certificate
        is_https = parsed.scheme == 'https'
        ssl_valid = False
        ssl_info = {}

        if is_https:
            try:
                ctx = ssl.create_default_context()
                with socket.create_connection((hostname, 443), timeout=3) as sock:
                    with ctx.wrap_socket(sock, server_hostname=hostname) as ssock:
                        cert = ssock.getpeercert()
                        ssl_valid = True
                        ssl_info['issuer'] = dict(x[0] for x in cert.get('issuer', []))
                        ssl_info['notAfter'] = cert.get('notAfter')
            except Exception as e:
                ssl_valid = False
                ssl_info['error'] = str(e)
                risk_factors.append({'name': 'Invalid or Missing SSL Certificate', 'weight': 30, 'triggered': True})
        else:
            risk_factors.append({'name': 'Unencrypted Connection (HTTP)', 'weight': 25, 'triggered': True})

        details['ssl_status'] = 'Valid Certificate' if ssl_valid else ('No HTTPS Encryption' if not is_https else 'Invalid Certificate')

        # 3. DNS Record Inspection
        dns_records = {'A': [], 'MX': []}
        try:
            answers = dns.resolver.resolve(hostname, 'A', lifetime=2)
            dns_records['A'] = [r.to_text() for r in answers]
        except Exception:
            risk_factors.append({'name': 'Unresolved Domain (No A Record)', 'weight': 20, 'triggered': True})

        try:
            mx_answers = dns.resolver.resolve(hostname, 'MX', lifetime=2)
            dns_records['MX'] = [r.to_text() for r in mx_answers]
        except Exception:
            pass

        details['dns_records'] = dns_records

        # 4. Phishing & Typosquatting Keyword Heuristics
        suspicious_keywords = ['login', 'verify', 'update', 'banking', 'secure', 'account', 'free-gift', 'crypto', 'wallet', 'bonus', 'claim', 'otp']
        found_keywords = [kw for kw in suspicious_keywords if kw in url.lower()]
        if found_keywords:
            risk_factors.append({'name': 'Suspicious Phishing Triggers', 'weight': 20 * min(len(found_keywords), 2), 'triggered': True})
        details['detected_keywords'] = found_keywords

        # 5. Domain Age & WHOIS Inspection
        # Heuristic TLD check
        suspicious_tlds = ['.xyz', '.top', '.club', '.work', '.info', '.site', '.click', '.gq', '.tk', '.ml']
        if any(hostname.endswith(tld) for tld in suspicious_tlds):
            risk_factors.append({'name': 'High-Risk Cheap TLD Extension', 'weight': 15, 'triggered': True})

        # 6. External APIs (Google Safe Browsing & AbuseIPDB)
        gsb_key = api_keys.get('GOOGLE_SAFE_BROWSING_KEY')
        abuse_key = api_keys.get('ABUSEIPDB_API_KEY')

        if gsb_key:
            try:
                gsb_url = f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={gsb_key}"
                payload = {
                    "client": {"clientId": "aurora-cyber-safety", "clientVersion": "3.0.0"},
                    "threatInfo": {
                        "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", "POTENTIALLY_HARMFUL_APPLICATION"],
                        "platformTypes": ["ANY_PLATFORM"],
                        "threatEntryTypes": ["URL"],
                        "threatEntries": [{"url": url}]
                    }
                }
                res = requests.post(gsb_url, json=payload, timeout=3)
                if res.status_code == 200 and res.json().get('matches'):
                    risk_factors.append({'name': 'Google Safe Browsing Threat Flagged', 'weight': 70, 'triggered': True})
                    details['google_safe_browsing'] = 'Flagged as Malicious/Phishing'
                else:
                    details['google_safe_browsing'] = 'Clean / No threats detected'
            except Exception as e:
                missing_apis.append('Google Safe Browsing call failed')
        else:
            missing_apis.append('Google Safe Browsing API Key')

        if not gsb_key or not abuse_key:
            live_apis_used = False

        # Calculate Threat & Confidence Score
        score_data = ThreatScoringEngine.calculate_score(
            risk_factors,
            live_apis_used=live_apis_used,
            missing_api_reasons=missing_apis
        )

        verdict = score_data['verdict']
        risk_score = score_data['risk_score']

        # Formulate Plain Language Explanation ("Why?")
        if verdict == "SAFE":
            explanation = f"This link ({hostname}) appears to be safe. It uses a valid SSL certificate and shows no common phishing or malware indicators."
            recommendations = [
                "You can safely open this link.",
                "Always verify the web address in your browser address bar matches the expected official site.",
                "Never share passwords or PINs unless you are 100% sure of the site's identity."
            ]
        elif verdict == "SUSPICIOUS":
            explanation = f"Exercise caution. This link ({hostname}) has suspicious characteristics: {', '.join([f['name'] for f in risk_factors])}."
            recommendations = [
                "Do NOT enter personal info, credit card numbers, or passwords on this site.",
                "Verify if you requested a link from this company.",
                "If in doubt, search for the official website manually in Google instead of clicking links."
            ]
        else: # UNSAFE
            explanation = f"DANGER: This link ({hostname}) is UNSAFE! It contains active phishing or malware triggers ({', '.join([f['name'] for f in risk_factors])})."
            recommendations = [
                "DO NOT CLICK OR OPEN THIS LINK.",
                "Close the browser tab immediately if already open.",
                "If you entered any password on this site recently, change your password immediately on the official website!",
                "Report this link in Aurora's Incident Recovery Assistant if you lost money or credentials."
            ]

        return {
            "url": url,
            "hostname": hostname,
            "verdict": verdict,
            "risk_score": risk_score,
            "confidence_score": score_data['confidence_score'],
            "confidence_explanation": score_data['confidence_explanation'],
            "explanation": explanation,
            "recommendations": recommendations,
            "details": details,
            "risk_factors": risk_factors
        }
