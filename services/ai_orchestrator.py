import json
from database.db import db
from database.models import AnalysisHistory, User
from services.url_analyzer import URLAnalyzer
from services.email_analyzer import EmailAnalyzer
from services.malware_analyzer import MalwareAnalyzer
from services.device_security import DeviceSecurityAuditor
from services.notification_manager import NotificationManager
from services.logger import aurora_logger

class AIOrchestrator:
    @staticmethod
    def process_request(user_id, analysis_type, payload, file_path=None, filename=None):
        """
        Standardized Pipeline:
        Validate -> Analyze -> Calculate Risk & Confidence -> Generate Explanation -> Save DB -> Notify -> Return Standard JSON
        """
        # Fetch user & user custom API keys
        user = User.query.get(user_id) if user_id else None
        api_keys = user.get_api_keys() if user else {}

        # 1. Validation & Dispatch
        if analysis_type == 'url':
            target_url = payload.get('url', '').strip()
            if not target_url:
                raise ValueError("URL parameter is required.")
            result_data = URLAnalyzer.analyze(target_url, api_keys=api_keys)
            target_str = target_url

        elif analysis_type == 'email':
            raw_content = payload.get('email_content', '').strip()
            if not raw_content and not file_path:
                raise ValueError("Email content or .eml file is required.")
            
            if file_path:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    raw_content = f.read()

            result_data = EmailAnalyzer.analyze_raw_text_or_eml(raw_content, filename=filename)
            target_str = filename if filename else (payload.get('subject') or raw_content[:50] + '...')

        elif analysis_type == 'malware':
            if not file_path or not filename:
                raise ValueError("File upload is required for malware analysis.")
            result_data = MalwareAnalyzer.analyze_file(file_path, filename, api_keys=api_keys)
            target_str = filename

        elif analysis_type == 'device':
            client_data = payload.get('client_data', {})
            result_data = DeviceSecurityAuditor.audit_device(client_data)
            target_str = "Current Device & Browser Environment"

        else:
            raise ValueError(f"Unknown analysis type: {analysis_type}")

        # Extract normalized attributes
        verdict = result_data.get('verdict', 'SAFE')
        risk_score = result_data.get('risk_score', result_data.get('health_score', 0))
        confidence_score = result_data.get('confidence_score', 95)
        explanation = result_data.get('explanation', result_data.get('summary', ''))
        recommendations = result_data.get('recommendations', [])

        # 2. Save Analysis Record to SQLite Database
        history_record = None
        if user_id:
            try:
                history_record = AnalysisHistory(
                    user_id=user_id,
                    analysis_type=analysis_type,
                    target=target_str[:480],
                    verdict=verdict,
                    risk_score=risk_score,
                    confidence_score=confidence_score,
                    explanation=explanation,
                    recommendations_json=json.dumps(recommendations),
                    result_json=json.dumps(result_data)
                )
                db.session.add(history_record)
                db.session.commit()
                aurora_logger.info(f"Analysis saved for user {user_id}: {analysis_type} -> {verdict} ({risk_score})")

                # 3. Create Notification
                notif_category = 'success' if verdict == 'SAFE' or verdict == 'EXCELLENT' else ('danger' if verdict == 'UNSAFE' else 'warning')
                notif_title = f"{analysis_type.upper()} Check Result: {verdict}"
                notif_msg = f"Your {analysis_type} check for '{target_str[:30]}' returned {verdict} (Risk: {risk_score}/100)."
                
                NotificationManager.create_notification(
                    user_id=user_id,
                    title=notif_title,
                    message=notif_msg,
                    category=notif_category,
                    action_link=f"#history"
                )
            except Exception as e:
                db.session.rollback()
                aurora_logger.error(f"Error saving analysis history: {str(e)}")

        return {
            "history_id": history_record.id if history_record else None,
            "analysis_type": analysis_type,
            "target": target_str,
            "verdict": verdict,
            "risk_score": risk_score,
            "confidence_score": confidence_score,
            "confidence_explanation": result_data.get('confidence_explanation', 'Standard calculation'),
            "explanation": explanation,
            "recommendations": recommendations,
            "details": result_data.get('details', {}),
            "risk_factors": result_data.get('risk_factors', []),
            "result_data": result_data
        }
