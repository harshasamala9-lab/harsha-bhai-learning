import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', os.urandom(32).hex())
    MONGO_URI = os.getenv('MONGO_URI') or 'mongodb://localhost:27017/harsha_bhai_learning'
    JWT_SECRET = os.getenv('JWT_SECRET', os.urandom(32).hex())
    ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'harsha_bhai')
    ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'Admin@123')
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', 'uploads/answers')
    MAX_CONTENT_LENGTH = int(os.getenv('MAX_CONTENT_LENGTH', 16777216))
    ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt', 'zip', 'rar', 'png', 'jpg', 'jpeg'}
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Strict'
    PERMANENT_SESSION_LIFETIME = 28800
    REMEMBER_COOKIE_DURATION = 86400
    REMEMBER_COOKIE_SECURE = True
    REMEMBER_COOKIE_HTTPONLY = True
    WTF_CSRF_TIME_LIMIT = 3600
    WTF_CSRF_SSL_STRICT = True
