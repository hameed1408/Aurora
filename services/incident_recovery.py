import uuid
from datetime import datetime

class IncidentRecoveryAssistant:
    @staticmethod
    def process_incident(data):
        incident_type = data.get('incident_type', 'Social Media Hack')
        affected_account = data.get('affected_account', 'N/A')
        date_occurred = data.get('date_occurred', datetime.now().strftime('%Y-%m-%d'))
        financial_loss = float(data.get('financial_loss', 0.0))
        description = data.get('description', '')

        ref_number = f"AUR-INC-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

        recovery_steps = []
        evidence_checklist = [
            "Take screenshots of all suspicious SMS, WhatsApp messages, or emails.",
            "Save transaction Reference IDs, UTR numbers, and bank account statements.",
            "Record exact dates, times, and phone numbers/email addresses of the scammer.",
            "Keep the original email or link URL where you entered details."
        ]

        if "Financial" in incident_type or "UPI" in incident_type or financial_loss > 0:
            attack_type = "Online Financial Scam / Unauthorized UPI Transfer"
            recovery_steps = [
                "🚨 Step 1: Call your Bank Helpline immediately to freeze your Debit/Credit Card and block NetBanking.",
                "🚨 Step 2: Call the Official Cybercrime Helpline (1930 in India / local national cyber emergency hotline) to report financial fraud within the golden hour.",
                "Step 3: Change your UPI PIN, ATM PIN, and NetBanking passwords immediately from a secure device.",
                "Step 4: File a Cybercrime Complaint using Aurora's Complaint Assistant to generate official documents for your bank.",
                "Step 5: Do NOT transfer any money to unknown persons promising to recover your funds."
            ]

        elif "WhatsApp" in incident_type or "Social Media" in incident_type:
            attack_type = "Social Media Account Hijacking / OTP Fraud"
            recovery_steps = [
                "Step 1: Open WhatsApp/App settings and attempt to log in again with your phone number to request a new SMS OTP.",
                "Step 2: Warn your close contacts on SMS or social media that your account was compromised and NOT to send money if requested.",
                "Step 3: Enable Two-Step Verification (PIN) inside WhatsApp/Instagram settings once access is restored.",
                "Step 4: Go to Security Settings -> 'Where You're Logged In' and click 'Log Out of All Devices'."
            ]

        elif "Ransomware" in incident_type or "Encrypted" in incident_type:
            attack_type = "Ransomware / File Encryption Attack"
            recovery_steps = [
                "Step 1: Disconnect your computer immediately from Wi-Fi, Ethernet internet, and Bluetooth.",
                "Step 2: Do NOT pay the ransom! Paying scammers rarely recovers your files and encourages further attacks.",
                "Step 3: Check NoMoreRansom.org (Europol free decryption tool initiative) to see if a free decryption tool exists for your ransomware family.",
                "Step 4: Backup encrypted files to an offline external hard drive in case a decryption key is released in the future."
            ]

        else: # Compromised Email / Identity Theft
            attack_type = "Email Account Compromise / Credential Theft"
            recovery_steps = [
                "Step 1: Reset your primary email password immediately using a strong 16+ character passphrase.",
                "Step 2: Turn ON Two-Factor Authentication (2FA) using Google/Microsoft Authenticator app.",
                "Step 3: Check your email 'Auto-Forwarding Rules' to ensure the hacker didn't set up secret forwarding of your incoming mail.",
                "Step 4: Log out of all active sessions across all devices."
            ]

        return {
            "reference_number": ref_number,
            "incident_type": incident_type,
            "attack_classification": attack_type,
            "date_occurred": date_occurred,
            "affected_account": affected_account,
            "financial_loss": financial_loss,
            "description": description,
            "recovery_steps": recovery_steps,
            "evidence_checklist": evidence_checklist,
            "official_guidance": "If financial loss occurred, report immediately to National Cyber Crime Portal (cybercrime.gov.in) or call 1930."
        }
