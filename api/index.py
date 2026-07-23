"""
Vercel serverless entry point for Harsha Bhai Learning - Programmar.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Override config for production
os.environ['FLASK_ENV'] = 'production'
# Only override MONGO_URI if it's set in Vercel env
_mongo_uri = os.environ.get('MONGO_URI', '')
if _mongo_uri:
    os.environ['MONGO_URI'] = _mongo_uri
os.environ['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'vercel-deploy-key-2026')
os.environ['JWT_SECRET'] = os.environ.get('JWT_SECRET', 'vercel-jwt-key-2026')
os.environ['PORT'] = '8000'
os.environ['UPLOAD_FOLDER'] = '/tmp/uploads'

# Import and create app
from app import app

# Vercel looks for 'app' variable (WSGI callable)
# The app is already created via create_app() at module level in app.py
