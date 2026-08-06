import os
from flask import Flask
from flask_cors import CORS
from flask_login import LoginManager
from config import config_by_name
from database.db import db
from database.models import User
from services.error_handler import register_error_handlers
from services.logger import aurora_logger

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(config_by_name[config_name])

    # Enable CORS
    CORS(app)

    # Initialize Database
    db.init_app(app)

    # Initialize Flask-Login
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'main.index'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register Error Handlers
    register_error_handlers(app)

    # Register Blueprints
    from routes.auth import auth_bp
    from routes.api_analyzer import analyzer_bp
    from routes.api_recovery import recovery_bp
    from routes.api_complaints import complaint_bp
    from routes.api_teacher import teacher_bp
    from routes.api_checklist import checklist_bp
    from routes.api_history import history_bp
    from routes.api_notifications import notifications_bp
    from routes.api_settings import settings_bp
    from routes.api_dashboard import dashboard_bp
    from routes.api_intel import intel_bp
    from routes.api_expo import expo_bp
    from routes.main import main_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(analyzer_bp)
    app.register_blueprint(recovery_bp)
    app.register_blueprint(complaint_bp)
    app.register_blueprint(teacher_bp)
    app.register_blueprint(checklist_bp)
    app.register_blueprint(history_bp)
    app.register_blueprint(notifications_bp)
    app.register_blueprint(settings_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(intel_bp)
    app.register_blueprint(expo_bp)
    app.register_blueprint(main_bp)

<<<<<<< HEAD
    # Ensure Upload Folder exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

=======
>>>>>>> bfc128c6a9cfcbb5ee97c89937227b3203fe324c
    # Create tables automatically inside context
    with app.app_context():
        db.create_all()
        aurora_logger.info("Database tables initialized successfully.")

    return app

app = create_app()

if __name__ == '__main__':
<<<<<<< HEAD
    port = int(os.environ.get('PORT', 5000))
    debug_mode = os.environ.get('FLASK_ENV', 'development') == 'development'
    print(f"🚀 Starting Project Aurora - AI Cyber Safety Companion Server on port {port}...")
    app.run(host='0.0.0.0', port=port, debug=debug_mode)
=======
    print("🚀 Starting Project Aurora - AI Cyber Safety Companion Server...")
    app.run(host='127.0.0.1', port=5000, debug=True)
>>>>>>> bfc128c6a9cfcbb5ee97c89937227b3203fe324c
