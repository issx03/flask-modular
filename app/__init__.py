from flask import Flask
import logging
import os

def create_app():
    app = Flask(__name__)

    # Configuración de Logging
    if not os.path.exists('logs'):
        os.makedirs('logs')
        
    logging.basicConfig(
        filename='logs/app.log', 
        level=logging.INFO,
        format='%(asctime)s %(levelname)s: %(message)s'
    )

    # Registro de Blueprints
    from app.api.endpoints import api_bp
    from app.routes import web_bp

    app.register_blueprint(api_bp, url_prefix='/api')
    app.register_blueprint(web_bp)

    return app