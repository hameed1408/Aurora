import os
from flask import Blueprint, request, current_app
from flask_login import current_user
from werkzeug.utils import secure_filename
from services.ai_orchestrator import AIOrchestrator
from services.error_handler import success_response, error_response

analyzer_bp = Blueprint('api_analyzer', __name__, url_prefix='/api/analyze')

def save_uploaded_file(file_obj):
    if not file_obj:
        return None, None
    upload_dir = current_app.config['UPLOAD_FOLDER']
    upload_dir.mkdir(exist_ok=True)
    filename = secure_filename(file_obj.filename)
    filepath = upload_dir / filename
    file_obj.save(filepath)
    return str(filepath), filename

@analyzer_bp.route('/url', methods=['POST'])
def analyze_url():
    data = request.get_json() or {}
    user_id = current_user.id if current_user.is_authenticated else None
    try:
        res = AIOrchestrator.process_request(user_id=user_id, analysis_type='url', payload=data)
        return success_response(data=res, message="URL analysis completed.")
    except ValueError as e:
        return error_response(str(e), "INVALID_PAYLOAD")
    except Exception as e:
        return error_response(f"URL analysis error: {str(e)}", "ANALYSIS_FAILED")

@analyzer_bp.route('/email', methods=['POST'])
def analyze_email():
    user_id = current_user.id if current_user.is_authenticated else None
    filepath, filename = None, None
    data = {}

    if 'file' in request.files:
        file_obj = request.files['file']
        filepath, filename = save_uploaded_file(file_obj)
    else:
        data = request.get_json() or {}

    try:
        res = AIOrchestrator.process_request(
            user_id=user_id,
            analysis_type='email',
            payload=data,
            file_path=filepath,
            filename=filename
        )
        return success_response(data=res, message="Email analysis completed.")
    except ValueError as e:
        return error_response(str(e), "INVALID_PAYLOAD")
    except Exception as e:
        return error_response(f"Email analysis error: {str(e)}", "ANALYSIS_FAILED")

@analyzer_bp.route('/malware', methods=['POST'])
def analyze_malware():
    user_id = current_user.id if current_user.is_authenticated else None
    if 'file' not in request.files:
        return error_response("Please upload a file to analyze.", "FILE_MISSING")

    file_obj = request.files['file']
    if not file_obj.filename:
        return error_response("Selected file has no filename.", "INVALID_FILE")

    filepath, filename = save_uploaded_file(file_obj)
    try:
        res = AIOrchestrator.process_request(
            user_id=user_id,
            analysis_type='malware',
            payload={},
            file_path=filepath,
            filename=filename
        )
        return success_response(data=res, message="Malware file scan completed.")
    except ValueError as e:
        return error_response(str(e), "INVALID_PAYLOAD")
    except Exception as e:
        return error_response(f"File scan error: {str(e)}", "ANALYSIS_FAILED")

@analyzer_bp.route('/device', methods=['POST'])
def analyze_device():
    user_id = current_user.id if current_user.is_authenticated else None
    data = request.get_json() or {}
    try:
        res = AIOrchestrator.process_request(user_id=user_id, analysis_type='device', payload=data)
        return success_response(data=res, message="Device health audit completed.")
    except Exception as e:
        return error_response(f"Device audit error: {str(e)}", "AUDIT_FAILED")
