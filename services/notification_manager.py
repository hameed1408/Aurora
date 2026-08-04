from database.db import db
from database.models import Notification
from services.logger import aurora_logger

class NotificationManager:
    @staticmethod
    def create_notification(user_id, title, message, category='info', action_link=None):
        try:
            notification = Notification(
                user_id=user_id,
                title=title,
                message=message,
                category=category,
                action_link=action_link
            )
            db.session.add(notification)
            db.session.commit()
            aurora_logger.info(f"Notification created for user {user_id}: {title}")
            return notification
        except Exception as e:
            db.session.rollback()
            aurora_logger.error(f"Failed to create notification: {str(e)}")
            return None

    @staticmethod
    def create_educational_reminder(user_id, topic):
        reminders = {
            '2fa': {
                'title': '🛡️ Security Tip: Enable Two-Factor Authentication',
                'message': 'Adding 2FA to your WhatsApp, Gmail, and banking accounts blocks 99% of automated hacking attempts!',
                'category': 'info',
                'action_link': '#checklist'
            },
            'passwords': {
                'title': '🔑 Password Health Check',
                'message': 'Avoid reusing passwords across websites. Use passphrase phrases like "BlueDragon#Coffee2026!" instead.',
                'category': 'warning',
                'action_link': '#checklist'
            },
            'phishing': {
                'title': '🎣 Spotting Phishing Scams',
                'message': 'Banks will never ask for your PIN, OTP, or password over SMS or phone call. Always double check link URLs!',
                'category': 'info',
                'action_link': '#url_analyzer'
            },
            'updates': {
                'title': '📲 Keep Devices Updated',
                'message': 'Software updates fix dangerous security vulnerabilities. Make sure your phone and browser auto-update is ON.',
                'category': 'success',
                'action_link': '#device_security'
            }
        }
        item = reminders.get(topic, reminders['phishing'])
        return NotificationManager.create_notification(
            user_id=user_id,
            title=item['title'],
            message=item['message'],
            category=item['category'],
            action_link=item['action_link']
        )
