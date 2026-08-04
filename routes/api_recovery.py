from flask import Blueprint, request, make_response
from flask_login import current_user
from database.db import db
from database.models import IncidentReport
from services.incident_recovery import IncidentRecoveryAssistant
from services.pdf_generator import PDFGenerator
from services.error_handler import success_response, error_response
from services.notification_manager import NotificationManager
import json

recovery_bp = Blueprint('api_recovery', __name__, url_prefix='/api/recovery')

@recovery_bp.route('/submit', methods=['POST'])
def submit_incident():
    data = request.get_json() or {}
    user_id = current_user.id if current_user.is_authenticated else None

    processed = IncidentRecoveryAssistant.process_incident(data)

    incident_rec = None
    if user_id:
        try:
            incident_rec = IncidentReport(
                user_id=user_id,
                reference_number=processed['reference_number'],
                incident_type=processed['incident_type'],
                date_occurred=processed['date_occurred'],
                affected_account=processed['affected_account'],
                financial_loss=processed['financial_loss'],
                description=processed['description'],
                recovery_steps_json=json.dumps(processed['recovery_steps']),
                evidence_notes=json.dumps(processed['evidence_checklist'])
            )
            db.session.add(incident_rec)
            db.session.commit()

            # Create notification
            NotificationManager.create_notification(
                user_id=user_id,
                title="🚨 Emergency Incident Report Created",
                message=f"Incident Ref #{processed['reference_number']} saved. Review your recovery action plan and download your PDF.",
                category="danger",
                action_link="#history"
            )
        except Exception as e:
            db.session.rollback()

    result_payload = processed
    result_payload['report_id'] = incident_rec.id if incident_rec else None

    return success_response(data=result_payload, message="Emergency incident plan generated.")

@recovery_bp.route('/pdf/<int:report_id>', methods=['GET'])
def download_incident_pdf(report_id):
    incident = IncidentReport.query.get(report_id)
    if not incident:
        return error_response("Incident report not found.", "NOT_FOUND", status_code=404)

    incident_data = incident.to_dict()
    incident_data['attack_classification'] = incident.incident_type
    incident_data['evidence_checklist'] = json.loads(incident.evidence_notes) if incident.evidence_notes else []

    pdf_bytes = PDFGenerator.generate_incident_pdf(incident_data)

    response = make_response(pdf_bytes)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename=Aurora_Incident_Report_{incident.reference_number}.pdf'
    return response
