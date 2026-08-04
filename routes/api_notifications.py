from flask import Blueprint, request
from flask_login import current_user
from database.db import db
from database.models import Notification
from services.error_handler import success_response, error_response

notifications_bp = Blueprint('api_notifications', __name__, url_prefix='/api/notifications')

@notifications_bp.route('', methods=['GET'])
def get_notifications():
    if not current_user.is_authenticated:
        return success_response(data={"unread_count": 0, "notifications": []})

    notifications = Notification.query.filter_by(user_id=current_user.id).order_by(Notification.created_at.desc()).limit(30).all()
    unread_cnt = sum(1 for n in notifications if not n.is_read)

    return success_response(data={
        "unread_count": unread_cnt,
        "notifications": [n.to_dict() for n in notifications]
    })

@notifications_bp.route('/read/<int:notif_id>', methods=['POST'])
def mark_read(notif_id):
    if not current_user.is_authenticated:
        return error_response("Auth required", "UNAUTHORIZED", status_code=401)

    n = Notification.query.filter_by(id=notif_id, user_id=current_user.id).first()
    if n:
        n.is_read = True
        db.session.commit()

    return success_response(message="Notification marked as read.")

@notifications_bp.route('/read-all', methods=['POST'])
def mark_all_read():
    if not current_user.is_authenticated:
        return error_response("Auth required", "UNAUTHORIZED", status_code=401)

    Notification.query.filter_by(user_id=current_user.id, is_read=False).update({Notification.is_read: True})
    db.session.commit()
    return success_response(message="All notifications marked as read.")

@notifications_bp.route('/clear', methods=['POST'])
def clear_notifications():
    if not current_user.is_authenticated:
        return error_response("Auth required", "UNAUTHORIZED", status_code=401)

    Notification.query.filter_by(user_id=current_user.id).delete()
    db.session.commit()
    return success_response(message="Notification list cleared.")
