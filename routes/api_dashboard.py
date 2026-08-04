from flask import Blueprint
from flask_login import current_user
from database.models import AnalysisHistory, IncidentReport, Complaint, SafetyChecklist, Notification
from services.error_handler import success_response

dashboard_bp = Blueprint('api_dashboard', __name__, url_prefix='/api/dashboard')

@dashboard_bp.route('/stats', methods=['GET'])
def get_stats():
    if not current_user.is_authenticated:
        return success_response(data={
            "security_score": 85,
            "score_verdict": "GOOD",
            "device_health": "EXCELLENT",
            "checklist_pct": 50,
            "total_scans": 0,
            "incidents_logged": 0,
            "complaints_generated": 0,
            "recent_scans": [],
            "notifications": []
        })

    user_id = current_user.id

    analyses = AnalysisHistory.query.filter_by(user_id=user_id).order_by(AnalysisHistory.created_at.desc()).all()
    total_scans = len(analyses)
    unsafe_count = sum(1 for a in analyses if a.verdict == 'UNSAFE')
    suspicious_count = sum(1 for a in analyses if a.verdict == 'SUSPICIOUS')

    incidents_cnt = IncidentReport.query.filter_by(user_id=user_id).count()
    complaints_cnt = Complaint.query.filter_by(user_id=user_id).count()

    # Calculate Checklist percentage
    checklists = SafetyChecklist.query.filter_by(user_id=user_id).all()
    completed_cnt = sum(1 for c in checklists if c.is_completed)
    checklist_pct = int((completed_cnt / 8) * 100) if checklists else 50

    # Dynamic Security Score Calculation
    base_score = 70 + (checklist_pct * 0.25)
    score_deduction = (unsafe_count * 15) + (suspicious_count * 5)
    final_score = int(max(10, min(100, base_score - score_deduction)))

    if final_score >= 85:
        score_verdict = "EXCELLENT"
        score_desc = "Your digital environment is well protected!"
    elif final_score >= 60:
        score_verdict = "GOOD"
        score_desc = "Your safety score is good. Complete your checklist to reach 100%!"
    else:
        score_verdict = "NEEDS ATTENTION"
        score_desc = "Warning: Multiple threats or unaddressed security items detected!"

    recent_scans = [a.to_dict() for a in analyses[:5]]
    recent_notifs = [n.to_dict() for n in Notification.query.filter_by(user_id=user_id).order_by(Notification.created_at.desc()).limit(5).all()]

    return success_response(data={
        "security_score": final_score,
        "score_verdict": score_verdict,
        "score_description": score_desc,
        "device_health": "EXCELLENT" if final_score >= 70 else "NEEDS ATTENTION",
        "checklist_pct": checklist_pct,
        "total_scans": total_scans,
        "unsafe_count": unsafe_count,
        "suspicious_count": suspicious_count,
        "incidents_logged": incidents_cnt,
        "complaints_generated": complaints_cnt,
        "recent_scans": recent_scans,
        "notifications": recent_notifs
    })
