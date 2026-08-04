from flask import Blueprint, request
from services.threat_intel import ThreatIntelligenceService
from services.error_handler import success_response, error_response

intel_bp = Blueprint('api_intel', __name__, url_prefix='/api/intel')

@intel_bp.route('/feed', methods=['GET'])
def get_feed():
    feed = ThreatIntelligenceService.get_threat_feed()
    return success_response(data=feed)

@intel_bp.route('/ioc', methods=['POST'])
def search_ioc():
    data = request.get_json() or {}
    query = data.get('query', '').strip()
    if not query:
        return error_response("Please enter an IP, domain, or file hash to search.", "QUERY_REQUIRED")

    result = ThreatIntelligenceService.search_ioc(query)
    return success_response(data=result, message="IOC lookup completed.")
