from flask import Blueprint, request, jsonify
from ..services import cip_service

cip_bp = Blueprint('cip_bp', __name__)

@cip_bp.route('/deploy', methods=['POST'])
def deploy_resource():
    data = request.json
    resource_name = data.get('resource_name')
    provider = data.get('provider')
    
    if not resource_name or not provider:
        return jsonify({"status": "error", "message": "Resource name and provider are required."}), 400
    
    result = cip_service.create_local_bucket(resource_name, provider)
    return jsonify(result)