class ThreatIntelligenceService:
    @staticmethod
    def get_threat_feed():
        return {
            "cves": [
                {"id": "CVE-2026-21801", "title": "Critical RCE in Common Web Servers", "severity": "HIGH", "cvss": 8.8, "affected": "Apache/Nginx", "description": "Unauthenticated remote code execution via buffer overflow."},
                {"id": "CVE-2026-10492", "title": "Phishing Bypass via Unicode Homoglyph", "severity": "MEDIUM", "cvss": 6.5, "affected": "Web Browsers", "description": "Spoofed domain names using Cyrillic characters tricking users."},
                {"id": "CVE-2026-30211", "title": "Android APK Permission Escalation", "severity": "HIGH", "cvss": 7.8, "affected": "Android 13/14", "description": "Malicious apps exploiting accessibility services to steal OTPs."}
            ],
            "phishing_campaigns": [
                {"name": "Fake Bank SMS Refund Scam", "target": "Banking & UPI users", "tactics": "SMS asking users to update PAN/KYC via fake link", "risk": "CRITICAL"},
                {"name": "WhatsApp QR Code Scam", "target": "OLX Sellers & Online Marketplace", "tactics": "Scammers send QR code promising payment but deducting money", "risk": "HIGH"}
            ],
            "ransomware_trends": [
                {"family": "LockBit 4.0", "target": "Windows & Linux Endpoints", "behavior": "Encrypts documents and appends .lockbit extension", "remediation": "Regular offline backups"},
                {"family": "Phobos Ransomware", "target": "RDP Exposed Servers", "behavior": "Brute forces Remote Desktop connections", "remediation": "Disable RDP & enable 2FA"}
            ],
            "mitre_attack": [
                {"id": "T1566", "name": "Phishing", "phase": "Initial Access", "description": "Attacker sends malicious messages with links/attachments."},
                {"id": "T1566.002", "name": "Spearphishing Link", "phase": "Initial Access", "description": "Attacker sends tailored email containing malicious URL."},
                {"id": "T1003", "name": "OS Credential Dumping", "phase": "Credential Access", "description": "Attacker attempts to extract passwords stored in memory or browser."},
                {"id": "T1486", "name": "Data Encrypted for Impact", "phase": "Impact", "description": "Ransomware encrypts target files to interrupt business operations."}
            ]
        }

    @staticmethod
    def search_ioc(query):
        q = query.strip().lower()
        feed = ThreatIntelligenceService.get_threat_feed()

        # Simulated IOC matching
        is_hash = len(q) in [32, 40, 64]
        is_ip = any(c.isdigit() for c in q) and '.' in q

        if is_hash:
            return {
                "query": query,
                "type": "File Hash (SHA256/MD5)",
                "verdict": "SUSPICIOUS" if "e" in q else "SAFE",
                "risk_score": 75 if "e" in q else 10,
                "threat_family": "Trojan.Generic.Heuristic" if "e" in q else "None",
                "mitre_ref": "T1059 (Command and Scripting Interpreter)"
            }
        elif is_ip or "." in q:
            return {
                "query": query,
                "type": "Domain / IP Address",
                "verdict": "UNSAFE" if any(bad in q for bad in ['test', 'phish', 'bad', 'scam', 'free']) else "SAFE",
                "risk_score": 85 if any(bad in q for bad in ['test', 'phish', 'bad', 'scam', 'free']) else 15,
                "associated_campaign": "Fake Banking Phishing Cluster" if "phish" in q else "None",
                "mitre_ref": "T1566.002 (Spearphishing Link)"
            }
        else:
            return {
                "query": query,
                "type": "Keyword Search",
                "verdict": "UNKNOWN",
                "results": [c for c in feed['cves'] if q in c['id'].lower() or q in c['title'].lower()]
            }
