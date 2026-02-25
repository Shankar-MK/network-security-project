# backend/app/__init__.py

from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    CORS(app) # Enables Cross-Origin Resource Sharing

    # --- Add this new Health Check route ---
    @app.route('/health')
    def health_check():
        return "Backend server is alive and responding!"
    # -----------------------------------------

    # Import and register the blueprints for our API endpoints
    from .api.cip_routes import cip_bp
    from .api.ptet_routes import ptet_bp

    app.register_blueprint(cip_bp, url_prefix='/api/cip')
    app.register_blueprint(ptet_bp, url_prefix='/api/ptet')

    return app