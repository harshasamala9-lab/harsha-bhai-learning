"""
Harsha Bhai Learning - Programmar
Run this file to start the application.

Usage:
  python run.py              # Development mode
  python run.py --seed       # Seed database first, then start
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

if '--seed' in sys.argv:
    print("Seeding database...")
    from seed_data import seed_data
    seed_data()
    print("Database seeded!")

from app import app, socketio
import os

if __name__ == '__main__':
    # Auto-seeding happens inside create_app()
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'

    print("=" * 60)
    print("  HARSHA BHAI LEARNING - PROGRAMMAR")
    print("  Running on http://localhost:" + str(port))
    print("=" * 60)
    print()
    print("  Admin:  http://localhost:" + str(port) + "/admin")
    print("  Login:  http://localhost:" + str(port) + "/login")
    print("  Mobile APK: http://localhost:" + str(port) + "/download/apk")
    print()

    socketio.run(app, host='0.0.0.0', port=port, debug=debug, allow_unsafe_werkzeug=True, log_output=False)
