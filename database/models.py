from datetime import datetime
import json
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    role = db.Column(db.String(20), default='user')
    api_keys_json = db.Column(db.Text, default='{}')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    analyses = db.relationship('AnalysisHistory', backref='user', lazy=True, cascade='all, delete-orphan')
    incidents = db.relationship('IncidentReport', backref='user', lazy=True, cascade='all, delete-orphan')
    complaints = db.relationship('Complaint', backref='user', lazy=True, cascade='all, delete-orphan')
    chats = db.relationship('ChatHistory', backref='user', lazy=True, cascade='all, delete-orphan')
    notifications = db.relationship('Notification', backref='user', lazy=True, cascade='all, delete-orphan')
    checklist_items = db.relationship('SafetyChecklist', backref='user', lazy=True, cascade='all, delete-orphan')
    settings = db.relationship('UserSettings', backref='user', uselist=False, lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def get_api_keys(self):
        try:
            return json.loads(self.api_keys_json) if self.api_keys_json else {}
        except Exception:
            return {}

    def set_api_keys(self, keys_dict):
        self.api_keys_json = json.dumps(keys_dict)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat()
        }


class AnalysisHistory(db.Model):
    __tablename__ = 'analysis_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    analysis_type = db.Column(db.String(50), nullable=False) # url, email, malware, device
    target = db.Column(db.String(500), nullable=False)
    verdict = db.Column(db.String(20), nullable=False) # SAFE, SUSPICIOUS, UNSAFE
    risk_score = db.Column(db.Integer, nullable=False) # 0-100
    confidence_score = db.Column(db.Integer, nullable=False) # 0-100
    explanation = db.Column(db.Text, nullable=False)
    recommendations_json = db.Column(db.Text, default='[]')
    result_json = db.Column(db.Text, default='{}')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def get_recommendations(self):
        try:
            return json.loads(self.recommendations_json) if self.recommendations_json else []
        except Exception:
            return []

    def get_result(self):
        try:
            return json.loads(self.result_json) if self.result_json else {}
        except Exception:
            return {}

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'analysis_type': self.analysis_type,
            'target': self.target,
            'verdict': self.verdict,
            'risk_score': self.risk_score,
            'confidence_score': self.confidence_score,
            'explanation': self.explanation,
            'recommendations': self.get_recommendations(),
            'result': self.get_result(),
            'created_at': self.created_at.isoformat()
        }


class IncidentReport(db.Model):
    __tablename__ = 'incident_reports'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    reference_number = db.Column(db.String(50), unique=True, nullable=False)
    incident_type = db.Column(db.String(100), nullable=False)
    date_occurred = db.Column(db.String(50), nullable=False)
    affected_account = db.Column(db.String(150), nullable=True)
    financial_loss = db.Column(db.Float, default=0.0)
    description = db.Column(db.Text, nullable=False)
    recovery_steps_json = db.Column(db.Text, default='[]')
    evidence_notes = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(50), default='ACTIVE')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def get_recovery_steps(self):
        try:
            return json.loads(self.recovery_steps_json) if self.recovery_steps_json else []
        except Exception:
            return []

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'reference_number': self.reference_number,
            'incident_type': self.incident_type,
            'date_occurred': self.date_occurred,
            'affected_account': self.affected_account,
            'financial_loss': self.financial_loss,
            'description': self.description,
            'recovery_steps': self.get_recovery_steps(),
            'evidence_notes': self.evidence_notes,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class Complaint(db.Model):
    __tablename__ = 'complaints'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    complaint_number = db.Column(db.String(50), unique=True, nullable=False)
    complaint_type = db.Column(db.String(100), nullable=False)
    victim_name = db.Column(db.String(150), nullable=False)
    victim_email = db.Column(db.String(150), nullable=False)
    victim_phone = db.Column(db.String(50), nullable=False)
    suspect_details = db.Column(db.Text, nullable=True)
    loss_amount = db.Column(db.Float, default=0.0)
    incident_description = db.Column(db.Text, nullable=False)
    authority_guidance_json = db.Column(db.Text, default='{}')
    status = db.Column(db.String(50), default='DRAFT')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def get_authority_guidance(self):
        try:
            return json.loads(self.authority_guidance_json) if self.authority_guidance_json else {}
        except Exception:
            return {}

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'complaint_number': self.complaint_number,
            'complaint_type': self.complaint_type,
            'victim_name': self.victim_name,
            'victim_email': self.victim_email,
            'victim_phone': self.victim_phone,
            'suspect_details': self.suspect_details,
            'loss_amount': self.loss_amount,
            'incident_description': self.incident_description,
            'authority_guidance': self.get_authority_guidance(),
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }


class ChatHistory(db.Model):
    __tablename__ = 'chat_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    session_id = db.Column(db.String(50), nullable=False)
    user_message = db.Column(db.Text, nullable=False)
    ai_response_json = db.Column(db.Text, nullable=False) # Stores 5-step structured dict
    language = db.Column(db.String(20), default='English')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def get_ai_response(self):
        try:
            return json.loads(self.ai_response_json) if self.ai_response_json else {}
        except Exception:
            return {'simple_explanation': self.ai_response_json}

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'session_id': self.session_id,
            'user_message': self.user_message,
            'ai_response': self.get_ai_response(),
            'language': self.language,
            'created_at': self.created_at.isoformat()
        }


class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(20), default='info') # info, success, warning, danger
    action_link = db.Column(db.String(150), nullable=True)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'title': self.title,
            'message': self.message,
            'category': self.category,
            'action_link': self.action_link,
            'is_read': self.is_read,
            'created_at': self.created_at.isoformat()
        }


class SafetyChecklist(db.Model):
    __tablename__ = 'safety_checklists'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    item_key = db.Column(db.String(50), nullable=False) # e.g. password_strong, 2fa_enabled
    is_completed = db.Column(db.Boolean, default=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'item_key': self.item_key,
            'is_completed': self.is_completed,
            'updated_at': self.updated_at.isoformat()
        }


class UserSettings(db.Model):
    __tablename__ = 'user_settings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    theme = db.Column(db.String(20), default='dark')
    high_contrast = db.Column(db.Boolean, default=False)
    large_text = db.Column(db.Boolean, default=False)
    simple_language = db.Column(db.Boolean, default=False)
    notifications_enabled = db.Column(db.Boolean, default=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'theme': self.theme,
            'high_contrast': self.high_contrast,
            'large_text': self.large_text,
            'simple_language': self.simple_language,
            'notifications_enabled': self.notifications_enabled,
            'updated_at': self.updated_at.isoformat()
        }
