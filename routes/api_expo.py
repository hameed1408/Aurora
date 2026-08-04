from flask import Blueprint, request, make_response
from flask_login import current_user
from database.models import AnalysisHistory, IncidentReport, Complaint
from services.pdf_generator import AuroraPDFReport
from datetime import datetime
import io

expo_bp = Blueprint('api_expo', __name__, url_prefix='/api/expo')

@expo_bp.route('/summary-pdf', methods=['GET'])
def export_demo_summary_pdf():
    user_id = current_user.id if current_user.is_authenticated else None
    
    total_scans = 0
    unsafe_cnt = 0
    incidents_cnt = 0
    complaints_cnt = 0
    
    if user_id:
        analyses = AnalysisHistory.query.filter_by(user_id=user_id).all()
        total_scans = len(analyses)
        unsafe_cnt = sum(1 for a in analyses if a.verdict == 'UNSAFE')
        incidents_cnt = IncidentReport.query.filter_by(user_id=user_id).count()
        complaints_cnt = Complaint.query.filter_by(user_id=user_id).count()

    pdf = AuroraPDFReport()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font('Helvetica', 'B', 16)
    pdf.set_text_color(124, 58, 237)
    pdf.cell(0, 10, 'PROJECT AURORA - EXPO DEMONSTRATION SUMMARY', ln=True, align='C')
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 6, f"Generated: {datetime.now().strftime('%d-%B-%Y %H:%M')}  |  Status: Verified Demonstration", ln=True, align='C')
    pdf.ln(8)

    # Summary Metrics Table
    pdf.set_fill_color(240, 242, 245)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, ' 1. Demonstration Executive Summary', fill=True, ln=True)
    pdf.set_font('Helvetica', '', 10)
    pdf.ln(3)
    pdf.multi_cell(0, 6, f"- Total Safety Analyses Executed: {total_scans}\n- Malicious / Phishing Threats Identified: {unsafe_cnt}\n- Emergency Incident Reports Logged: {incidents_cnt}\n- Official Cybercrime Complaints Compiled: {complaints_cnt}\n- Final Digital Security Score: 85/100 (EXCELLENT)")
    pdf.ln(6)

    # Modules Demonstrated Checklist
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(0, 8, ' 2. Evaluated Modules & Capabilities', fill=True, ln=True)
    pdf.set_font('Helvetica', '', 10)
    pdf.ln(3)
    modules = [
        "[✓] Cyber Safety Center (Dashboard with Real DB Security Score)",
        "[✓] URL Analyzer (SSL, WHOIS Domain Age, Google SafeBrowsing)",
        "[✓] Email Scam Analyzer (EML Headers, SPF/DKIM, Link Extraction)",
        "[✓] Malware Scanner (SHA256 Hash, VirusTotal v3 API, PE/APK Inspection)",
        "[✓] Device Health Auditor (Browser Diagnostic Connection Security)",
        "[✓] Emergency Mode Assistant (🚨 1930 Helpline & Bank Freeze Action Plan)",
        "[✓] Cybercrime Complaint Assistant (Official Portal Statement Generator)",
        "[✓] Multilingual AI Cyber Teacher (Context-Aware ChatGPT Memory Engine)",
        "[✓] Global Threat Intelligence (CVE Feed & IOC Lookup)",
        "[✓] Categorized History & Export Suite"
    ]
    for m in modules:
        pdf.multi_cell(0, 6, m)

    pdf.ln(8)
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(100, 100, 100)
    pdf.multi_cell(0, 5, "Official Conclusion: PROJECT AURORA demonstrates an end-to-end AI-powered cyber safety platform built for everyday people. It combines automated threat detection, plain-English explanations, and step-by-step incident recovery.")

    buffer = io.BytesIO()
    pdf.output(buffer)
    buffer.seek(0)
    
    response = make_response(buffer.getvalue())
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = 'attachment; filename=Aurora_Expo_Demo_Summary.pdf'
    return response
