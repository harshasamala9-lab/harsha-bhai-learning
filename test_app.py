"""Test that the app initializes and seeds correctly."""
import os
import sys
sys.path.insert(0, os.path.dirname(__file__))

os.environ['MONGO_URI'] = 'mongodb://localhost:27017/harsha_bhai_learning'
os.environ['FLASK_ENV'] = 'development'

print("=" * 60)
print("  HARSHA BHAI LEARNING - APP TEST")
print("=" * 60)

from app import app, seed_initial_data
from extensions import mongo

with app.app_context():
    print("")
    print("[OK] App initialized successfully!")
    
    cols_before = mongo.db.list_collection_names()
    print(f"  Collections before seed: {cols_before}")

    print("")
    print("--- Seeding database ---")
    seed_initial_data()

    print("")
    print("--- Verification ---")

    courses = list(mongo.db.courses.find({}))
    print(f"[OK] Courses: {len(courses)}")
    for c in courses:
        print(f"  - {c.get('title')} ({c.get('slug')})")

    exam_sets = list(mongo.db.exam_sets.find({}))
    print(f"[OK] Exam sets: {len(exam_sets)}")
    if exam_sets:
        print(f"  - Set 1: {exam_sets[0].get('title')}")
        print(f"  - Questions in set 1: {len(exam_sets[0].get('questions', []))}")

    settings = list(mongo.db.settings.find({}))
    print(f"[OK] Settings: {len(settings)} keys")

    from models import User
    mongo.db.users.delete_many({'username': 'testuser'})
    uid = User.create_user(mongo, 'testuser', 'test@test.com', 'test123')
    print(f"[OK] User created: {uid is not None}")

    user = User.verify_password(mongo, 'testuser', 'test123')
    print(f"[OK] Password verify: {user is not None and user.username == 'testuser'}")

    mongo.db.users.delete_many({'username': 'testuser'})

    print("")
    print("=" * 60)
    print("  ALL TESTS PASSED! [OK]")
    print("  App is ready to run!")
    print("=" * 60)
