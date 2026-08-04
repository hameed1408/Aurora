import pytest
from services.incident_recovery import IncidentRecoveryAssistant
from services.complaint_builder import ComplaintBuilder

def test_incident_recovery():
    data = {
        'incident_type': 'Online Financial Scam',
        'affected_account': 'SBI NetBanking',
        'financial_loss': 15000,
        'description': 'Received SMS with fake link, clicked and entered OTP.'
    }
    processed = IncidentRecoveryAssistant.process_incident(data)
    assert processed['reference_number'].startswith('AUR-INC-')
    assert len(processed['recovery_steps']) > 0
    assert len(processed['evidence_checklist']) > 0

def test_complaint_builder():
    data = {
        'complaint_type': 'UPI Fraud',
        'victim_name': 'John Doe',
        'victim_email': 'john@example.com',
        'victim_phone': '9876543210',
        'suspect_details': 'UPI ID: scammer@paytm',
        'loss_amount': 5000,
        'description': 'Scammer asked for PIN to receive refund.'
    }
    complaint = ComplaintBuilder.generate_complaint(data)
    assert complaint['complaint_number'].startswith('AUR-CMP-')
    assert 'OFFICIAL CYBERCRIME COMPLAINT STATEMENT' in complaint['formatted_complaint_text']
