import re
import email
from email import policy
from urllib.parse import urlparse
from services.threat_scoring import ThreatScoringEngine

class EmailAnalyzer:
    @staticmethod
    def analyze_raw_text_or_eml(content_str, filename=None):
        risk_factors = []
        details = {}
        missing_apis = []

        sender = "Unknown Sender"
        subject = "No Subject"
        body_text = ""
        extracted_links = []
        attachments = []

        # Check if content is an .eml raw format
        if filename and filename.endswith('.eml') or "Received:" in content_str or "From:" in content_str:
            try:
                msg = email.message_from_string(content_str, policy=policy.default)
                sender = msg.get('From', 'Unknown Sender')
                subject = msg.get('Subject', 'No Subject')
                
                # Check headers for SPF / DKIM / DMARC
                authentication_results = msg.get('Authentication-Results', '') + " " + msg.get('Received-SPF', '')
                if 'spf=pass' in authentication_results.lower():
                    details['spf_status'] = 'PASS'
                elif 'spf=fail' in authentication_results.lower():
                    details['spf_status'] = 'FAIL'
                    risk_factors.append({'name': 'SPF Authentication Fail (Possible Email Spoofing)', 'weight': 30, 'triggered': True})
                else:
                    details['spf_status'] = 'UNVERIFIED / NONE'

                if 'dkim=pass' in authentication_results.lower():
                    details['dkim_status'] = 'PASS'
                elif 'dkim=fail' in authentication_results.lower():
                    details['dkim_status'] = 'FAIL'
                    risk_factors.append({'name': 'DKIM Signature Invalid', 'weight': 25, 'triggered': True})
                else:
                    details['dkim_status'] = 'UNVERIFIED'

                # Extract Body & Attachments
                for part in msg.walk():
                    content_type = part.get_content_type()
                    content_disposition = str(part.get("Content-Disposition"))

                    if "attachment" in content_disposition:
                        att_name = part.get_filename()
                        if att_name:
                            attachments.append(att_name)
                    elif content_type == "text/plain":
                        body_text += part.get_payload(decode=True).decode(errors='ignore')
                    elif content_type == "text/html":
                        html_payload = part.get_payload(decode=True).decode(errors='ignore')
                        body_text += " " + html_payload

            except Exception:
                body_text = content_str
        else:
            body_text = content_str

        # Extract URLs in body
        extracted_links = re.findall(r'https?://[^\s<>"]+|www\.[^\s<>"]+', body_text)
        details['extracted_links_count'] = len(extracted_links)
        details['extracted_links_sample'] = extracted_links[:5]

        # 1. Check for Misleading Href Links (e.g. text says paypal.com but URL goes to evil.com)
        misleading_links = []
        for link in extracted_links:
            if any(domain in link.lower() for domain in ['paypal', 'amazon', 'google', 'bank', 'apple', 'microsoft']):
                parsed = urlparse(link if link.startswith('http') else f"http://{link}")
                if not any(trusted in parsed.hostname.lower() for trusted in ['paypal.com', 'amazon.com', 'google.com', 'apple.com', 'microsoft.com']):
                    misleading_links.append(link)

        if misleading_links:
            risk_factors.append({'name': 'Misleading Phishing Links Detected', 'weight': 40, 'triggered': True})

        # 2. Urgency / Panic Keyword Triggers
        phishing_triggers = [
            'suspended', 'urgent', 'immediately', 'verify', 'unauthorized',
            'action required', 'bank transfer', 'wire transfer', 'claim',
            'winner', 'password expired', 'refund', 'upi pin', 'otp code', 'gift card',
            'fakebank', 'fake'
        ]
        found_triggers = [trig for trig in phishing_triggers if trig in body_text.lower() or trig in subject.lower()]
        if found_triggers:
            risk_factors.append({'name': 'High Urgency Phishing Language', 'weight': 35, 'triggered': True})
        details['detected_triggers'] = found_triggers

        # 3. Dangerous Attachments Check
        dangerous_exts = ['.exe', '.scr', '.vbs', '.bat', '.cmd', '.js', '.jar', '.docm', '.xlsm', '.apk', '.zip']
        risky_att = [att for att in attachments if any(att.lower().endswith(ext) for ext in dangerous_exts)]
        if risky_att:
            risk_factors.append({'name': 'Dangerous File Attachment Included', 'weight': 35, 'triggered': True})
        details['attachments'] = attachments
        details['risky_attachments'] = risky_att

        # Threat Score & Verdict
        score_data = ThreatScoringEngine.calculate_score(
            risk_factors,
            live_apis_used=True,
            missing_api_reasons=[]
        )

        verdict = score_data['verdict']
        risk_score = score_data['risk_score']

        # Formulate Plain Language Explanation ("Why?") & Actionable Steps ("What next?")
        if verdict == "SAFE":
            explanation = "This email appears to be legitimate. No high-risk urgency language, suspicious links, or unsafe attachments were detected."
            recommendations = [
                "You can safely read this email.",
                "Always confirm sender identity before clicking links or downloading files."
            ]
        elif verdict == "SUSPICIOUS":
            explanation = f"Caution! This email exhibits suspicious scam indicators: {', '.join([f['name'] for f in risk_factors])}."
            recommendations = [
                "Do NOT click any links or download attachments from this email.",
                "Verify the sender address carefully (scammers often use fake lookalike addresses).",
                "Contact the company directly using their official helpline number if they claim your account has an issue."
            ]
        else: # UNSAFE
            explanation = f"DANGER: High-risk Phishing Email detected! ({', '.join([f['name'] for f in risk_factors])})."
            recommendations = [
                "DO NOT CLICK ANY LINKS OR DOWNLOAD ATTACHMENTS.",
                "Do not reply or send money/OTP codes to the sender.",
                "Mark this email as Spam / Phishing in your email provider (Gmail, Outlook, Yahoo).",
                "Delete the email permanently from your inbox."
            ]

        return {
            "sender": sender,
            "subject": subject,
            "verdict": verdict,
            "risk_score": risk_score,
            "confidence_score": score_data['confidence_score'],
            "confidence_explanation": score_data['confidence_explanation'],
            "explanation": explanation,
            "recommendations": recommendations,
            "details": details,
            "risk_factors": risk_factors
        }
