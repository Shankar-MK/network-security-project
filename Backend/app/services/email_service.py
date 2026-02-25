import smtplib
from email.message import EmailMessage

# Configuration for our local SMTP server
SMTP_HOST = "localhost"
SMTP_PORT = 1025

def send_local_phishing_simulation(to_email, subject, body):
    """Sends an email to the local debugging SMTP server."""
    try:
        msg = EmailMessage()
        msg.set_content(body, subtype='html')
        msg['Subject'] = subject
        msg['From'] = 'security-simulation@yourproject.com'
        msg['To'] = to_email

        # Connect to the local server and send the email
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            server.send_message(msg)
        
        return {"status": "success", "message": f"Email for {to_email} sent to local debug server."}

    except Exception as e:
        return {"status": "error", "message": str(e)}