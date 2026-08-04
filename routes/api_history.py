import csv
import io
from flask import Blueprint, request, make_response
from flask_login import current_user
from database.db import db
from database.models import AnalysisHistory, IncidentReport, Complaint, ChatHistory
from services.error_handler import success_response, error_response

history_bp = Blueprint('api_history', __name__, url_prefix='/api/history')

@history_bp.route('/<category>', methods=['GET'])
def get_history(category):
    if not current_user.is_authenticated:
        return success_response(data={"records": [], "total": 0})

    q = request.args.get('q', '').strip().lower()
    verdict_filter = request.args.get('verdict', '').strip().upper()
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 15))

    records = []

    if category in ['all', 'url', 'email', 'malware', 'device']:
        query = AnalysisHistory.query.filter_by(user_id=current_user.id)
        if category != 'all':
            query = query.filter_by(analysis_type=category)
        if verdict_filter in ['SAFE', 'SUSPICIOUS', 'UNSAFE']:
            query = query.filter_by(verdict=verdict_filter)
        if q:
            query = query.filter(AnalysisHistory.target.ilike(f"%{q}%"))

        paginated = query.order_by(AnalysisHistory.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
        records = [r.to_dict() for r in paginated.items]
        total = paginated.total

    elif category == 'incident':
        query = IncidentReport.query.filter_by(user_id=current_user.id)
        if q:
            query = query.filter((IncidentReport.reference_number.ilike(f"%{q}%")) | (IncidentReport.description.ilike(f"%{q}%")))
        paginated = query.order_by(IncidentReport.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
        records = [r.to_dict() for r in paginated.items]
        total = paginated.total

    elif category == 'complaint':
        query = Complaint.query.filter_by(user_id=current_user.id)
        if q:
            query = query.filter((Complaint.complaint_number.ilike(f"%{q}%")) | (Complaint.victim_name.ilike(f"%{q}%")))
        paginated = query.order_by(Complaint.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
        records = [r.to_dict() for r in paginated.items]
        total = paginated.total

    elif category == 'chat':
        query = ChatHistory.query.filter_by(user_id=current_user.id)
        if q:
            query = query.filter(ChatHistory.user_message.ilike(f"%{q}%"))
        paginated = query.order_by(ChatHistory.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
        records = [r.to_dict() for r in paginated.items]
        total = paginated.total
    else:
        return error_response(f"Invalid category: {category}", "INVALID_CATEGORY")

    return success_response(data={
        "category": category,
        "records": records,
        "total": total,
        "page": page,
        "per_page": per_page
    })

@history_bp.route('/delete/<int:history_id>', methods=['DELETE'])
def delete_history(history_id):
    if not current_user.is_authenticated:
        return error_response("Authentication required", "UNAUTHORIZED", status_code=401)

    rec = AnalysisHistory.query.filter_by(id=history_id, user_id=current_user.id).first()
    if not rec:
        return error_response("Record not found", "NOT_FOUND", status_code=404)

    db.session.delete(rec)
    db.session.commit()
    return success_response(message="History record deleted successfully.")

@history_bp.route('/export/<category>', methods=['GET'])
def export_history_csv(category):
    if not current_user.is_authenticated:
        return error_response("Authentication required", "UNAUTHORIZED", status_code=401)

    records = AnalysisHistory.query.filter_by(user_id=current_user.id).order_by(AnalysisHistory.created_at.desc()).all()

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'Type', 'Target', 'Verdict', 'Risk Score', 'Confidence Score', 'Date'])

    for r in records:
        writer.writerow([r.id, r.analysis_type, r.target, r.verdict, r.risk_score, r.confidence_score, r.created_at.isoformat()])

    response = make_response(output.getvalue())
    response.headers['Content-Type'] = 'text/csv'
    response.headers['Content-Disposition'] = f'attachment; filename=Aurora_History_Export_{category}.csv'
    return response
