from flask import Blueprint, request
from flask_login import login_user, logout_user, current_user, login_required
from database.db import db
from database.models import User, UserSettings, SafetyChecklist
from services.error_handler import success_response, error_response
from services.notification_manager import NotificationManager

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    username = data.get('username', '').strip()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')

    if not username or not email or not password:
        return error_response("Username, email, and password are required.", "INVALID_INPUT")

    if User.query.filter((User.username == username) | (User.email == email)).first():
        return error_response("Username or email is already registered.", "USER_EXISTS")

    user = User(username=username, email=email)
    user.set_password(password)
    
    db.session.add(user)
    db.session.commit()

    # Initialize default settings & checklist
    settings = UserSettings(user_id=user.id)
    db.session.add(settings)

    default_checklist = ['password_strong', '2fa_enabled', 'os_updated', 'browser_updated', 'antivirus_enabled', 'backup_available', 'recovery_email', 'recovery_phone']
    for item in default_checklist:
        db.session.add(SafetyChecklist(user_id=user.id, item_key=item, is_completed=False))

    db.session.commit()

    # Log in automatically
    login_user(user, remember=True)

    # Educational welcome notification
    NotificationManager.create_notification(
        user_id=user.id,
        title="👋 Welcome to Project Aurora!",
        message="Your AI Cyber Safety Companion is active. Start by checking your Security Score and completing your Safety Checklist.",
        category="success",
        action_link="#dashboard"
    )

    return success_response(data=user.to_dict(), message="Account created successfully!")

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    email_or_user = data.get('email', '').strip()
    password = data.get('password', '')
    remember = data.get('remember', True)

    if not email_or_user or not password:
        return error_response("Please enter your email and password.", "INVALID_INPUT")

    user = User.query.filter((User.email == email_or_user.lower()) | (User.username == email_or_user)).first()
    if not user or not user.check_password(password):
        return error_response("Invalid credentials. Please check your username/email and password.", "AUTH_FAILED", status_code=401)

    login_user(user, remember=remember)
    return success_response(data=user.to_dict(), message="Welcome back!")

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    logout_user()
    return success_response(message="Logged out successfully.")

@auth_bp.route('/me', methods=['GET'])
def get_me():
    if current_user.is_authenticated:
        return success_response(data=current_user.to_dict())
    return success_response(data={"authenticated": False})
