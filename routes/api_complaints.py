from flask import Blueprint, request, make_response
from flask_login import current_user
from database.db import db
from database.models import Complaint
from services.complaint_builder import ComplaintBuilder
from services.pdf_generator import PDFGenerator
from services.error_handler import success_response, error_response
from services.notification_manager import NotificationManager
import json

complaint_bp = Blueprint('api_complaints', __name__, url_prefix='/api/complaint')

@complaint_bp.route('/generate', methods=['POST'])
def generate_complaint():
    data = request.get_json() or {}
    user_id = current_user.id if current_user.is_authenticated else None

    compiled = ComplaintBuilder.generate_complaint(data)

    complaint_rec = None
    if user_id:
        try:
            complaint_rec = Complaint(
                user_id=user_id,
                complaint_number=compiled['complaint_number'],
                complaint_type=compiled['complaint_type'],
                victim_name=compiled['victim_name'],
                victim_email=compiled['victim_email'],
                victim_phone=compiled['victim_phone'],
                suspect_details=compiled['suspect_details'],
                loss_amount=compiled['loss_amount'],
                incident_description=compiled['description'],
                authority_guidance_json=json.dumps({
                    'required_documents': compiled['required_documents'],
                    'where_to_file': compiled['where_to_file']
                })
            )
            db.session.add(complaint_rec)
            db.session.commit()

            NotificationManager.create_notification(
                user_id=user_id,
                title="📄 Cybercrime Complaint Statement Generated",
                message=f"Complaint #{compiled['complaint_number']} is ready for download and official submission.",
                category="info",
                action_link="#history"
            )
        except Exception as e:
            db.session.rollback()

    res_data = compiled
    res_data['id'] = complaint_rec.id if complaint_rec else None

    return success_response(data=res_data, message="Cybercrime complaint statement compiled.")

@complaint_bp.route('/pdf/<int:complaint_id>', methods=['GET'])
def download_complaint_pdf(complaint_id):
    comp = Complaint.query.get(complaint_id)
    if not comp:
        return error_response("Complaint record not found.", "NOT_FOUND", status_code=404)

    comp_dict = comp.to_dict()
    comp_data = ComplaintBuilder.generate_complaint(comp_dict)

    pdf_bytes = PDFGenerator.generate_complaint_pdf(comp_data)

    response = make_response(pdf_bytes)
    response.headers['Content-Type'] = 'application/pdf'
    response.headers['Content-Disposition'] = f'attachment; filename=Aurora_Complaint_{comp.complaint_number}.pdf'
    return response
