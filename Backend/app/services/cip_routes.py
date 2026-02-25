# backend/app/api/cip_routes.py
from flask import Blueprint, request, jsonify
from ..services import cip_service

cip_bp = Blueprint('cip_bp', __name__)

@cip_bp.route('/deploy', methods=['POST'])
def deploy_resource():
    data = request.json
    bucket_name = data.get('bucket_name')
    if not bucket_name:
        return jsonify({"status": "error", "message": "Bucket name is required."}), 400

    result = cip_service.create_aws_s3_bucket(bucket_name)
    return jsonify(result)