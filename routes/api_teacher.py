import uuid
import json
from flask import Blueprint, request
from flask_login import current_user
from database.db import db
from database.models import ChatHistory, User
from services.ai_cyber_teacher import AICyberTeacher
from services.error_handler import success_response, error_response

teacher_bp = Blueprint('api_teacher', __name__, url_prefix='/api/teacher')

@teacher_bp.route('/ask', methods=['POST'])
def ask():
    data = request.get_json() or {}
    question = data.get('question', '').strip()
    language = data.get('language', 'English')
    session_id = data.get('session_id', str(uuid.uuid4()))

    if not question:
        return error_response("Please type a question for the AI Cyber Teacher.", "QUESTION_REQUIRED")

    user_id = current_user.id if current_user.is_authenticated else None
    user = User.query.get(user_id) if user_id else None
    api_keys = user.get_api_keys() if user else {}

    # Fetch previous context in current session
    previous_context = []
    if user_id:
        prev_chats = ChatHistory.query.filter_by(user_id=user_id, session_id=session_id).order_by(ChatHistory.created_at.asc()).limit(5).all()
        previous_context = [c.to_dict() for c in prev_chats]

    ai_response = AICyberTeacher.ask_question(
        question=question,
        language=language,
        session_id=session_id,
        previous_context=previous_context,
        api_keys=api_keys
    )

    if user_id:
        try:
            chat_rec = ChatHistory(
                user_id=user_id,
                session_id=session_id,
                user_message=question,
                ai_response_json=json.dumps(ai_response),
                language=language
            )
            db.session.add(chat_rec)
            db.session.commit()
        except Exception:
            db.session.rollback()

    return success_response(data={
        "session_id": session_id,
        "question": question,
        "language": language,
        "ai_response": ai_response
    }, message="AI Cyber Teacher response generated.")

@teacher_bp.route('/history', methods=['GET'])
def chat_history():
    if not current_user.is_authenticated:
        return success_response(data=[])

    history = ChatHistory.query.filter_by(user_id=current_user.id).order_by(ChatHistory.created_at.desc()).limit(20).all()
    return success_response(data=[c.to_dict() for c in history])
