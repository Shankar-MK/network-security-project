from flask import Blueprint, request, jsonify
from ..services import email_service

ptet_bp = Blueprint('ptet_bp', __name__)

@ptet_bp.route('/launch', methods=['POST'])
def launch_simulation():
    data = request.json
    target_email = data.get('email')
    role = data.get('role')

    if not target_email or not role:
        return jsonify({"status": "error", "message": "Target email and role are required."}), 400

    # Logic to generate email content based on role
    if role.lower() == 'finance':
        subject = "Urgent: Unpaid Invoice Attached"
        body = "<strong>Dear Team,</strong><br>Please review the attached invoice that is past due. Failure to pay will result in service suspension."
    else:  # Default for 'engineering' etc.
        subject = "Action Required: Your Repository Access"
        body = "<strong>Hi,</strong><br>Your access token for our Git server has expired. Please re-authenticate to avoid losing access."
    
    result = email_service.send_local_phishing_simulation(target_email, subject, body)
    return jsonify(result)