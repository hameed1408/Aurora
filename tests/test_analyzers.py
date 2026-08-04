import pytest
from services.url_analyzer import URLAnalyzer
from services.email_analyzer import EmailAnalyzer
from services.threat_scoring import ThreatScoringEngine

def test_threat_scoring():
    factors = [
        {'name': 'Raw IP Hostname', 'weight': 35, 'triggered': True},
        {'name': 'Unencrypted Connection', 'weight': 25, 'triggered': True}
    ]
    score_data = ThreatScoringEngine.calculate_score(factors, live_apis_used=False, missing_api_reasons=['No VT key'])
    assert score_data['risk_score'] == 60
    assert score_data['verdict'] == 'SUSPICIOUS'
    assert score_data['confidence_score'] == 65

def test_url_analyzer():
    res = URLAnalyzer.analyze('http://192.168.1.1/login-verify-account')
    assert res['verdict'] in ['SUSPICIOUS', 'UNSAFE']
    assert res['risk_score'] > 25
    assert len(res['recommendations']) > 0

def test_email_analyzer():
    raw_email = """From: scammer@fakebank.xyz
Subject: URGENT: Your bank account is suspended immediately!
Body: Click here to verify your bank transfer and OTP code.
"""
    res = EmailAnalyzer.analyze_raw_text_or_eml(raw_email)
    assert res['verdict'] in ['SUSPICIOUS', 'UNSAFE']
    assert len(res['details']['detected_triggers']) > 0
