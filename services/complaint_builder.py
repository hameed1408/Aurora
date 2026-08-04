import uuid
from datetime import datetime

class ComplaintBuilder:
    @staticmethod
    def generate_complaint(data):
        complaint_type = data.get('complaint_type', 'Online Financial Fraud')
        victim_name = data.get('victim_name', 'Anonymous Victim')
        victim_email = data.get('victim_email', '')
        victim_phone = data.get('victim_phone', '')
        suspect_details = data.get('suspect_details', 'Unknown Suspect')
        loss_amount = float(data.get('loss_amount', 0.0))
        description = data.get('description', '')

        complaint_number = f"AUR-CMP-{datetime.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:6].upper()}"

        required_documents = [
            "Government Photo ID Proof (Aadhaar / Voter ID / Passport / Driver License)",
            "Bank Statement highlighting fraudulent debit transaction(s)",
            "Screenshots of payment gateway / UPI confirmation screen showing UTR / Ref Number",
            "Copy of fraudulent SMS, WhatsApp chat, or email thread with suspect",
            "Police FIR / General Diary complaint copy (if previously lodged)"
        ]

        where_to_file = [
            "Official National Cyber Crime Reporting Portal: https://cybercrime.gov.in",
            "Cybercrime Helpline Number: 1930 (Available 24x7)",
            "Nearest Local Police Station Cyber Crime Cell"
        ]

        formatted_complaint_text = f"""
OFFICIAL CYBERCRIME COMPLAINT STATEMENT
Reference No: {complaint_number}
Date of Filing: {datetime.now().strftime('%d-%B-%Y')}

1. VICTIM INFORMATION:
   Name: {victim_name}
   Email: {victim_email}
   Contact Phone: {victim_phone}

2. INCIDENT CATEGORY:
   Category: {complaint_type}
   Financial Loss Amount: ₹{loss_amount:,.2f}

3. SUSPECT INFORMATION:
   Details / Phone / Account / Handle: {suspect_details}

4. DETAILED STATEMENT OF INCIDENT:
   {description}

5. PRAYER / RELIEF SOUGHT:
   I request the Cyber Crime Investigation Cell and Bank Authorities to urgently investigate this matter, freeze the suspect's bank account/wallet to recover funds, and take necessary legal action under relevant IT Act & IPC sections.

Declaration:
I hereby state that the information provided above is true and correct to the best of my knowledge.
        """.strip()

        return {
            "complaint_number": complaint_number,
            "complaint_type": complaint_type,
            "victim_name": victim_name,
            "victim_email": victim_email,
            "victim_phone": victim_phone,
            "suspect_details": suspect_details,
            "loss_amount": loss_amount,
            "description": description,
            "formatted_complaint_text": formatted_complaint_text,
            "required_documents": required_documents,
            "where_to_file": where_to_file
        }
