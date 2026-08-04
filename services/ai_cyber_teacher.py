import json
import requests

class AICyberTeacher:
    @staticmethod
    def ask_question(question, language='English', session_id=None, previous_context=None, api_keys=None):
        if api_keys is None:
            api_keys = {}
        if previous_context is None:
            previous_context = []

        openai_key = api_keys.get('OPENAI_API_KEY')

        # Detect topic from current question or previous context
        topic = AICyberTeacher._detect_topic(question, previous_context)

        # Attempt OpenAI API call if key exists
        if openai_key:
            try:
                context_summary = "\n".join([f"User: {c.get('user_message')}" for c in previous_context[-3:]])
                system_prompt = f"""
You are Aurora AI Cyber Teacher, a patient cybersecurity mentor for students, parents, and senior citizens.
Answer the user's question in {language}.
Previous Conversation Context:
{context_summary}

Active Topic: {topic}

STRICT REQUIREMENT: You MUST format your answer as a JSON object with these EXACT 8 keys:
1. "summary": (1 sentence executive summary)
2. "simple_explanation": (2-3 sentences in simple language, NO technical jargon)
3. "real_life_example": (A relatable everyday story or scenario)
4. "why_it_matters": (1-2 sentences on financial or privacy risk)
5. "how_to_stay_safe": [list of 3 clear actionable tips]
6. "things_to_avoid": [list of 3 common mistakes to avoid]
7. "useful_resources": [list of official helplines or portals like 1930 / cybercrime.gov.in]
8. "related_topics": [list of 3 related cybersecurity concepts to learn next]
                """
                headers = {
                    "Authorization": f"Bearer {openai_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": "gpt-3.5-turbo",
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": question}
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.7
                }
                res = requests.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=8)
                if res.status_code == 200:
                    content = res.json()['choices'][0]['message']['content']
                    parsed = json.loads(content)
                    parsed['topic'] = topic
                    parsed['confidence'] = 'High (OpenAI GPT-3.5 Engine)'
                    return parsed
            except Exception:
                pass # Fallback to local rule teacher engine

        # Offline Local Cybersecurity Knowledge Engine
        fallback_res = AICyberTeacher._local_fallback_engine(question, topic, language, previous_context)
        fallback_res['topic'] = topic
        fallback_res['confidence'] = 'High (Local Knowledge Base)'
        return fallback_res

    @staticmethod
    def _detect_topic(question, previous_context):
        q_lower = question.lower()
        
        # Keywords mapping
        if any(w in q_lower for w in ['phish', 'link', 'fake site', 'url', 'spoof']):
            return 'Phishing Scams'
        if any(w in q_lower for w in ['malware', 'virus', 'trojan', 'exe', 'apk']):
            return 'Malware & File Threats'
        if any(w in q_lower for w in ['ransom', 'encrypt', 'lock', 'crypto']):
            return 'Ransomware Protection'
        if any(w in q_lower for w in ['password', 'passphrase', 'pin', 'manager']):
            return 'Password Security'
        if any(w in q_lower for w in ['2fa', 'two-factor', 'authenticator', 'otp']):
            return 'Two-Factor Authentication (2FA)'
        if any(w in q_lower for w in ['upi', 'money', 'bank', 'olx', 'qr', 'transfer', 'fraud']):
            return 'UPI & Online Financial Fraud'
        if any(w in q_lower for w in ['hacked', 'incident', 'stolen', 'compromise', 'emergency']):
            return 'Incident Recovery'
        if any(w in q_lower for w in ['complaint', 'police', '1930', 'report', 'portal', 'law']):
            return 'Cybercrime Filing & Laws'
        if any(w in q_lower for w in ['wifi', 'browser', 'https', 'vpn', 'privacy']):
            return 'Safe Browsing & Privacy'
        if any(w in q_lower for w in ['example', 'give an example', 'show me', 'sample']):
            # Infer topic from previous context if follow-up
            if previous_context:
                last_msg = previous_context[-1].get('user_message', '').lower()
                return AICyberTeacher._detect_topic(last_msg, [])

        return 'Digital Safety Foundations'

    @staticmethod
    def _local_fallback_engine(question, topic, language, previous_context):
        q_lower = question.lower()

        # Follow-up example request handling
        if 'example' in q_lower:
            return {
                "summary": f"Real-World Scenario for {topic}",
                "simple_explanation": f"Here is a relatable scenario showing how {topic} tricks unsuspecting users in daily life.",
                "real_life_example": f"Example: You receive an urgent WhatsApp message: 'Your electricity bill is unpaid! Account will be disconnected in 1 hour. Pay ₹10 immediately via link http://power-update.xyz'. Entering your UPI PIN empties your bank account.",
                "why_it_matters": "Understanding real examples prevents falling victim to psychological panic tactics.",
                "how_to_stay_safe": [
                    "Never act in panic when receiving urgent disconnection threats.",
                    "Contact the official electricity board or utility helpline directly.",
                    "Verify link web addresses in Aurora URL Analyzer before clicking."
                ],
                "things_to_avoid": [
                    "Don't click links sent in SMS/WhatsApp from personal mobile numbers.",
                    "Don't share OTPs or UPI PINs on phone calls.",
                    "Don't transfer money to unknown personal GPay/PhonePe handles."
                ],
                "useful_resources": ["National Cybercrime Helpline: 1930", "Cybercrime Reporting Portal: cybercrime.gov.in"],
                "related_topics": ["Phishing Scams", "UPI PIN Golden Rule", "Emergency Mode"]
            }

        # Follow-up language request handling
        if 'telugu' in q_lower or language == 'Telugu':
            return {
                "summary": f"{topic} అవగాహన మార్గదర్శి",
                "simple_explanation": f"{topic} అనేది ఇంటర్నెట్ సైబర్ నేరగాళ్లు మీ ఖాతా వివరాలను లేదా డబ్బును దొంగిలించడానికి చేసే ప్రయత్నం.",
                "real_life_example": "ఉదాహరణ: మీ బ్యాంక్ ఖాతా బ్లాక్ చేయబడిందని, ఆధార్ వివరాలు అప్‌డేట్ చేయాలని నకిలీ లింక్ ద్వారా మెసేజ్ రావడం.",
                "why_it_matters": "అజాగ్రత్తగా ఉంటే బ్యాంక్ ఖాతాలోని డబ్బు పోయే ప్రమాదం ఉంది.",
                "how_to_stay_safe": [
                    "అనుమానాస్పద లింక్‌లపై ఎప్పుడూ క్లిక్ చేయవద్దు.",
                    "UPI PIN కేవలం డబ్బు పంపడానికి మాత్రమే, స్వీకరించడానికి కాదు.",
                    "OTP వివరాలను ఎవరికీ చెప్పవద్దు."
                ],
                "things_to_avoid": [
                    "తెలియని వ్యక్తులకు ఫోన్‌లో రహస్య పిన్ చెప్పవద్దు.",
                    "నకిలీ వెబ్‌సైట్లలో పాస్‌వర్డ్ నమోదు చేయవద్దు."
                ],
                "useful_resources": ["సైబర్ హెల్ప్‌లైన్ నంబర్: 1930", "portal: cybercrime.gov.in"],
                "related_topics": ["UPI భద్రత", "పాస్‌వర్డ్ అసిస్టెంట్", "అత్యవసర రికవరీ"]
            }

        # Topic Knowledge Modules
        if topic == 'Phishing Scams':
            return {
                "summary": "Phishing involves fake links, emails, or messages designed to steal login credentials.",
                "simple_explanation": "Phishing is a trick where scammers send fake emails, SMS, or links that look like real banks or companies to steal your passwords or money.",
                "real_life_example": "SMS received: 'Your SBI bank account is locked! Click http://sbi-update.xyz to fix it.' Clicking it leads to a fake login page that steals your password.",
                "why_it_matters": "Phishing accounts for over 80% of reported digital financial fraud incidents.",
                "how_to_stay_safe": [
                    "Always check the website domain name carefully in your browser address bar.",
                    "Never click suspicious links in unexpected SMS or emails.",
                    "Use Aurora's URL Analyzer to test suspicious links before clicking."
                ],
                "things_to_avoid": [
                    "Don't enter your password or UPI PIN on any site reached via SMS links.",
                    "Don't trust urgent threats like 'Account suspended in 10 minutes'.",
                    "Don't share OTP codes with anyone on phone calls."
                ],
                "useful_resources": ["National Cyber Crime Portal (cybercrime.gov.in)", "Cyber Helpline: 1930"],
                "related_topics": ["Two-Factor Authentication (2FA)", "Fake UPI Scams", "Password Managers"]
            }

        elif topic == 'UPI & Online Financial Fraud':
            return {
                "summary": "UPI Fraud tricks users into entering their PIN to receive money.",
                "simple_explanation": "UPI Fraud happens when scammers trick you into entering your UPI PIN to RECEIVE money, when in reality entering PIN always DEDUCTS money.",
                "real_life_example": "A buyer on OLX says: 'I am sending you ₹5,000 for your item! Click this QR code link and enter your UPI PIN to receive payment.' Your money gets stolen.",
                "why_it_matters": "Entering your UPI PIN NEVER adds money to your bank account—it ONLY approves outgoing transfers.",
                "how_to_stay_safe": [
                    "Remember the Golden Rule: You NEVER enter your UPI PIN to RECEIVE money!",
                    "UPI PIN is ONLY used for paying/sending money out.",
                    "Verify buyer/seller identity on apps like OLX before making transactions."
                ],
                "things_to_avoid": [
                    "Don't scan unknown QR codes sent by strangers on WhatsApp.",
                    "Don't click 'Collect Money' request links from unknown persons.",
                    "Don't share bank account OTPs with callers claiming to be bank officers."
                ],
                "useful_resources": ["Cybercrime Helpline Number: 1930", "RBI Banking Ombudsman (cms.rbi.org.in)"],
                "related_topics": ["Emergency Recovery Assistant", "Filing Cybercrime Complaints", "Online Banking Safety"]
            }

        elif topic == 'Ransomware Protection':
            return {
                "summary": "Ransomware encrypts your personal computer files and demands payment.",
                "simple_explanation": "Ransomware is dangerous malware that locks all your personal photos and files, then demands money (ransom) to unlock them.",
                "real_life_example": "Downloading a 'cracked' software file locks all your document files with a .locked extension and demands $500 in crypto.",
                "why_it_matters": "Paying ransom rarely restores your files and funds illegal hacking syndicates.",
                "how_to_stay_safe": [
                    "Keep regular backups of important photos and files on an offline USB drive.",
                    "Keep Microsoft Defender or antivirus active at all times.",
                    "Only download software from official app stores."
                ],
                "things_to_avoid": [
                    "Don't pay ransom money to cyber extortionists.",
                    "Don't download cracked games, pirated movies, or unverified email attachments.",
                    "Don't ignore Windows OS security update notifications."
                ],
                "useful_resources": ["NoMoreRansom.org (Free Decryption Tools)", "Europol Cybercrime Centre"],
                "related_topics": ["Data Backup Strategies", "Malware Scanners", "Browser Security"]
            }

        else: # Default Cybersecurity Knowledge Base
            return {
                "summary": "Digital safety precautions protect your identity, accounts, and money online.",
                "simple_explanation": f"Cybersecurity means taking simple daily precautions to protect your personal identity, accounts, and money while using the internet.",
                "real_life_example": f"Just like locking your front door when leaving home, cyber safety habits prevent digital intruders from invading your phone or computer.",
                "why_it_matters": "Proactive habits prevent financial loss and identity theft before attacks happen.",
                "how_to_stay_safe": [
                    "Use strong passwords and enable 2-Factor Authentication (2FA).",
                    "Think twice before clicking links or downloading unexpected files.",
                    "Run regular device health checks using Project Aurora."
                ],
                "things_to_avoid": [
                    "Don't share private photos or passwords over public Wi-Fi networks.",
                    "Don't ignore browser red warning screens.",
                    "Don't answer calls requesting your OTP or banking credentials."
                ],
                "useful_resources": ["National Cybercrime Helpline: 1930", "Project Aurora AI Companion"],
                "related_topics": ["Phishing Protection", "Device Health Scanner", "Incident Recovery Assistant"]
            }
