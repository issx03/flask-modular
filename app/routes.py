from flask import Blueprint, render_template_string
import socket

web_bp = Blueprint('web_bp', __name__)

@web_bp.route('/')
def index():
    return "<h1>Bienvenido a la Práctica 12</h1><p>Arquitectura Modular con Flask y Docker</p>"

@web_bp.route('/info')
def info():
    hostname = socket.gethostname()
    return f"<h3>Instancia: {hostname}</h3>"