from flask import Blueprint, request
from flask_login import current_user, login_required
from database.db import db
from database.models import UserSettings, User
from services.error_handler import success_response, error_response
from services.notification_manager import NotificationManager

settings_bp = Blueprint('api_settings', __name__, url_prefix='/api/settings')

@settings_bp.route('', methods=['GET'])
def get_settings():
    if not current_user.is_authenticated:
        return success_response(data={
            "theme": "dark",
            "high_contrast": False,
            "large_text": False,
            "simple_language": False,
            "notifications_enabled": True,
            "api_keys_status": {
                "VIRUSTOTAL_API_KEY": False,
                "OPENAI_API_KEY": False,
                "ABUSEIPDB_API_KEY": False,
                "GOOGLE_SAFE_BROWSING_KEY": False
            }
        })

    settings = UserSettings.query.filter_by(user_id=current_user.id).first()
    if not settings:
        settings = UserSettings(user_id=current_user.id)
        db.session.add(settings)
        db.session.commit()

    user_keys = current_user.get_api_keys()

    return success_response(data={
        "theme": settings.theme,
        "high_contrast": settings.high_contrast,
        "large_text": settings.large_text,
        "simple_language": settings.simple_language,
        "notifications_enabled": settings.notifications_enabled,
        "api_keys_status": {
            "VIRUSTOTAL_API_KEY": bool(user_keys.get('VIRUSTOTAL_API_KEY')),
            "OPENAI_API_KEY": bool(user_keys.get('OPENAI_API_KEY')),
            "ABUSEIPDB_API_KEY": bool(user_keys.get('ABUSEIPDB_API_KEY')),
            "GOOGLE_SAFE_BROWSING_KEY": bool(user_keys.get('GOOGLE_SAFE_BROWSING_KEY'))
        }
    })

@settings_bp.route('/keys', methods=['POST'])
@login_required
def update_api_keys():
    data = request.get_json() or {}
    vt_key = data.get('VIRUSTOTAL_API_KEY', '').strip()
    openai_key = data.get('OPENAI_API_KEY', '').strip()
    abuse_key = data.get('ABUSEIPDB_API_KEY', '').strip()
    gsb_key = data.get('GOOGLE_SAFE_BROWSING_KEY', '').strip()

    keys_dict = {
        "VIRUSTOTAL_API_KEY": vt_key,
        "OPENAI_API_KEY": openai_key,
        "ABUSEIPDB_API_KEY": abuse_key,
        "GOOGLE_SAFE_BROWSING_KEY": gsb_key
    }
    current_user.set_api_keys(keys_dict)
    db.session.commit()

    NotificationManager.create_notification(
        user_id=current_user.id,
        title="🔑 API Keys Updated",
        message="Your security API keys have been saved securely. Analysis confidence will increase when live services respond.",
        category="success"
    )

    return success_response(message="API Keys updated successfully.")

@settings_bp.route('/preferences', methods=['POST'])
@login_required
def update_preferences():
    data = request.get_json() or {}
    settings = UserSettings.query.filter_by(user_id=current_user.id).first()
    if not settings:
        settings = UserSettings(user_id=current_user.id)
        db.session.add(settings)

    settings.high_contrast = bool(data.get('high_contrast', False))
    settings.large_text = bool(data.get('large_text', False))
    settings.simple_language = bool(data.get('simple_language', False))
    settings.notifications_enabled = bool(data.get('notifications_enabled', True))

    db.session.commit()
    return success_response(data=settings.to_dict(), message="Preferences updated successfully.")
