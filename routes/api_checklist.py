from flask import Blueprint, request
from flask_login import current_user, login_required
from database.db import db
from database.models import SafetyChecklist
from services.error_handler import success_response, error_response
from services.notification_manager import NotificationManager

checklist_bp = Blueprint('api_checklist', __name__, url_prefix='/api/checklist')

DEFAULT_ITEMS = [
    {'key': 'password_strong', 'title': 'Strong Password Set', 'desc': '12+ chars with numbers, symbols, uppercase'},
    {'key': '2fa_enabled', 'title': 'Two-Factor Authentication (2FA)', 'desc': 'Enabled on Email, WhatsApp, and Banking'},
    {'key': 'os_updated', 'title': 'Operating System Updated', 'desc': 'Latest security patches installed'},
    {'key': 'browser_updated', 'title': 'Web Browser Updated', 'desc': 'Auto-update enabled for Chrome/Firefox/Edge'},
    {'key': 'antivirus_enabled', 'title': 'Antivirus Protection Active', 'desc': 'Microsoft Defender or Antivirus enabled'},
    {'key': 'backup_available', 'title': 'Data Backup Available', 'desc': 'Important photos/files backed up offline/cloud'},
    {'key': 'recovery_email', 'title': 'Recovery Email Configured', 'desc': 'Backup email added to main accounts'},
    {'key': 'recovery_phone', 'title': 'Recovery Phone Added', 'desc': 'Phone number verified for account recovery'}
]

@checklist_bp.route('', methods=['GET'])
def get_checklist():
    if not current_user.is_authenticated:
        # Return default uncompleted list for guests
        return success_response(data={
            "items": [{'item_key': i['key'], 'title': i['title'], 'desc': i['desc'], 'is_completed': False} for i in DEFAULT_ITEMS],
            "completion_percentage": 0,
            "completed_count": 0,
            "total_count": len(DEFAULT_ITEMS)
        })

    user_items = SafetyChecklist.query.filter_by(user_id=current_user.id).all()
    user_map = {item.item_key: item.is_completed for item in user_items}

    # Ensure all default items exist
    if len(user_items) < len(DEFAULT_ITEMS):
        for item in DEFAULT_ITEMS:
            if item['key'] not in user_map:
                new_item = SafetyChecklist(user_id=current_user.id, item_key=item['key'], is_completed=False)
                db.session.add(new_item)
                user_map[item['key']] = False
        db.session.commit()

    response_items = []
    completed_cnt = 0
    for i in DEFAULT_ITEMS:
        is_done = user_map.get(i['key'], False)
        if is_done:
            completed_cnt += 1
        response_items.append({
            'item_key': i['key'],
            'title': i['title'],
            'desc': i['desc'],
            'is_completed': is_done
        })

    completion_pct = int((completed_cnt / len(DEFAULT_ITEMS)) * 100)

    return success_response(data={
        "items": response_items,
        "completion_percentage": completion_pct,
        "completed_count": completed_cnt,
        "total_count": len(DEFAULT_ITEMS)
    })

@checklist_bp.route('/toggle', methods=['POST'])
@login_required
def toggle_item():
    data = request.get_json() or {}
    item_key = data.get('item_key')

    if not item_key:
        return error_response("item_key is required.", "INVALID_INPUT")

    item = SafetyChecklist.query.filter_by(user_id=current_user.id, item_key=item_key).first()
    if not item:
        item = SafetyChecklist(user_id=current_user.id, item_key=item_key, is_completed=True)
        db.session.add(item)
    else:
        item.is_completed = not item.is_completed

    db.session.commit()

    # Recalculate
    all_items = SafetyChecklist.query.filter_by(user_id=current_user.id).all()
    completed_cnt = sum(1 for i in all_items if i.is_completed)
    pct = int((completed_cnt / len(DEFAULT_ITEMS)) * 100)

    if pct == 100:
        NotificationManager.create_notification(
            user_id=current_user.id,
            title="🎉 100% Cyber Safety Checklist Completed!",
            message="Outstanding work! Your personal digital safety hygiene is fully updated.",
            category="success"
        )

    return success_response(data={
        "item_key": item_key,
        "is_completed": item.is_completed,
        "completion_percentage": pct
    }, message="Checklist item updated.")
