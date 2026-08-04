from flask import jsonify
from services.logger import error_logger

def success_response(data=None, message="Operation completed successfully", status_code=200):
    return jsonify({
        "success": True,
        "message": message,
        "data": data if data is not None else {}
    }), status_code

def error_response(error_message="An error occurred", code="GENERAL_ERROR", details=None, status_code=400):
    error_logger.error(f"Code: {code} | Message: {error_message} | Details: {details}")
    return jsonify({
        "success": False,
        "error": error_message,
        "code": code,
        "details": details if details is not None else {}
    }), status_code

def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(e):
        return error_response("Invalid request payload", "BAD_REQUEST", status_code=400)

    @app.errorhandler(401)
    def unauthorized(e):
        return error_response("Authentication required", "UNAUTHORIZED", status_code=401)

    @app.errorhandler(403)
    def forbidden(e):
        return error_response("Access forbidden", "FORBIDDEN", status_code=403)

    @app.errorhandler(404)
    def not_found(e):
        return error_response("Requested resource not found", "NOT_FOUND", status_code=404)

    @app.errorhandler(429)
    def rate_limit(e):
        return error_response("Too many requests. Please slow down.", "RATE_LIMITED", status_code=429)

    @app.errorhandler(500)
    def internal_error(e):
        error_logger.exception("500 Internal Server Error")
        return error_response("An unexpected internal error occurred. Our security team has been notified.", "INTERNAL_SERVER_ERROR", status_code=500)
