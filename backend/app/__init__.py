# backend/app/__init__.py

"""
Initialize the app package for the Phishing Detector backend.
This file defines reusable modules and functions that can be imported
in main.py.
"""

from flask import Blueprint

# Create a Blueprint for modular route registration
app_blueprint = Blueprint('app_blueprint', __name__)
