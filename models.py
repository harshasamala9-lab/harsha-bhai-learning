from datetime import datetime, timedelta
from bson.objectid import ObjectId
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
import bcrypt

class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.user_data = user_data
        self.username = user_data.get('username', '')
        self.email = user_data.get('email', '')
        self.role = user_data.get('role', 'user')
        self.is_premium = user_data.get('is_premium', False)
        self.is_active_user = user_data.get('is_active', True)
        self.created_at = user_data.get('created_at', datetime.utcnow())
        self.certificate_issued = user_data.get('certificate_issued', False)
        self.batch_progress = user_data.get('batch_progress', 0)
        self.exam_passed = user_data.get('exam_passed', False)
        self.python_unlocked = user_data.get('python_unlocked', False)
        self.python_progress = user_data.get('python_progress', 0)

    def get_id(self):
        return self.id

    def is_active(self):
        return self.is_active_user

    def is_admin(self):
        return self.role == 'admin'

    @staticmethod
    def create_user(mongo, username, email, password):
        users = mongo.db.users
        existing = users.find_one({'$or': [{'username': username}, {'email': email}]})
        if existing:
            return None
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        user_data = {
            'username': username,
            'email': email,
            'password': hashed,
            'role': 'user',
            'is_premium': False,
            'is_active': True,
            'created_at': datetime.utcnow(),
            'last_login': datetime.utcnow(),
            'certificate_issued': False,
            'batch_progress': 0,
            'exam_passed': False,
            'python_unlocked': False,
            'python_progress': 0,
            'daily_activity': []
        }
        result = users.insert_one(user_data)
        return str(result.inserted_id)

    @staticmethod
    def verify_password(mongo, username_or_email, password):
        users = mongo.db.users
        user = users.find_one({'$or': [{'username': username_or_email}, {'email': username_or_email}]})
        if not user:
            return None
        if bcrypt.checkpw(password.encode('utf-8'), user['password']):
            users.update_one({'_id': user['_id']}, {'$set': {'last_login': datetime.utcnow()}})
            users.update_one({'_id': user['_id']}, {'$push': {'daily_activity': {
                'date': datetime.utcnow().strftime('%Y-%m-%d'),
                'action': 'login',
                'timestamp': datetime.utcnow()
            }}})
            return User(user)
        return None

    @staticmethod
    def get_by_id(mongo, user_id):
        try:
            user = mongo.db.users.find_one({'_id': ObjectId(user_id)})
            if user:
                return User(user)
        except:
            pass
        return None

    @staticmethod
    def get_by_username(mongo, username):
        user = mongo.db.users.find_one({'username': username})
        if user:
            return User(user)
        return None


class Course:
    @staticmethod
    def get_all(mongo):
        return list(mongo.db.courses.find().sort('order', 1))

    @staticmethod
    def get_by_id(mongo, course_id):
        try:
            return mongo.db.courses.find_one({'_id': ObjectId(course_id)})
        except:
            return None

    @staticmethod
    def get_by_slug(mongo, slug):
        return mongo.db.courses.find_one({'slug': slug})

    @staticmethod
    def seed_courses(mongo):
        courses = [
            {
                'title': 'Batch Scripting',
                'slug': 'batch-scripting',
                'description': 'Complete Batch Scripting course by Automate With Rakesh. 46 videos covering basics to advanced automation.',
                'short_desc': 'Master Windows Batch Scripting with 46 hands-on tutorials',
                'icon': '📘',
                'color': '#2196F3',
                'order': 1,
                'is_locked': False,
                'unlock_condition': None,
                'total_lessons': 46,
                'created_at': datetime.utcnow()
            },
            {
                'title': 'Python Programming',
                'slug': 'python-programming',
                'description': 'Python programming from basics to advanced. Unlocked after passing Batch Scripting exam.',
                'short_desc': 'Complete Python course — unlock after Batch exam',
                'icon': '🐍',
                'color': '#4CAF50',
                'order': 2,
                'is_locked': True,
                'unlock_condition': 'batch_exam_passed',
                'total_lessons': 0,
                'created_at': datetime.utcnow()
            },
            {
                'title': 'Shell Scripting',
                'slug': 'shell-scripting',
                'description': 'Bash/Shell scripting for Linux/Mac. Real-world automation scripts.',
                'short_desc': 'Linux Shell scripting for automation',
                'icon': '🐚',
                'color': '#FF9800',
                'order': 3,
                'is_locked': True,
                'unlock_condition': 'python_completed',
                'total_lessons': 30,
                'created_at': datetime.utcnow()
            }
        ]
        for course in courses:
            existing = mongo.db.courses.find_one({'slug': course['slug']})
            if not existing:
                mongo.db.courses.insert_one(course)


class Lesson:
    @staticmethod
    def get_by_course(mongo, course_id):
        return list(mongo.db.lessons.find({'course_id': course_id}).sort('order', 1))

    @staticmethod
    def get_by_id(mongo, lesson_id):
        try:
            return mongo.db.lessons.find_one({'_id': ObjectId(lesson_id)})
        except:
            return None

    @staticmethod
    def get_by_module(mongo, course_id, module):
        return list(mongo.db.lessons.find({'course_id': course_id, 'module': module}).sort('order', 1))

    @staticmethod
    def get_modules(mongo, course_id):
        return list(mongo.db.lessons.aggregate([
            {'$match': {'course_id': course_id}},
            {'$group': {'_id': '$module', 'title': {'$first': '$module_title'}, 'order': {'$first': '$module_order'}, 'count': {'$sum': 1}}},
            {'$sort': {'order': 1}}
        ]))

    @staticmethod
    def seed_lessons(mongo, course_id):
        pass


class Exam:
    @staticmethod
    def get_all_sets(mongo):
        return list(mongo.db.exam_sets.find().sort('set_number', 1))

    @staticmethod
    def get_set(mongo, set_number):
        return mongo.db.exam_sets.find_one({'set_number': int(set_number)})

    @staticmethod
    def seed_exams(mongo):
        if mongo.db.exam_sets.count_documents({}) > 0:
            return
        from seed_exam_data import EXAM_SETS
        for exam_set in EXAM_SETS:
            mongo.db.exam_sets.insert_one(exam_set)

    @staticmethod
    def create_submission(mongo, user_id, set_number, answers, file_path=None, file_name=None):
        submission = {
            'user_id': user_id,
            'set_number': int(set_number),
            'answers': answers,
            'file_path': file_path,
            'file_name': file_name,
            'status': 'pending',
            'score': None,
            'total_marks': 100,
            'tab_switches': 0,
            'fullscreen_exits': 0,
            'time_taken': 0,
            'submitted_at': datetime.utcnow(),
            'graded_at': None,
            'graded_by': None
        }
        result = mongo.db.exam_submissions.insert_one(submission)
        return str(result.inserted_id)

    @staticmethod
    def get_submissions(mongo, status=None):
        query = {}
        if status:
            query['status'] = status
        return list(mongo.db.exam_submissions.find(query).sort('submitted_at', -1))

    @staticmethod
    def get_user_submissions(mongo, user_id):
        return list(mongo.db.exam_submissions.find({'user_id': user_id}).sort('submitted_at', -1))

    @staticmethod
    def get_submission(mongo, submission_id):
        try:
            return mongo.db.exam_submissions.find_one({'_id': ObjectId(submission_id)})
        except:
            return None

    @staticmethod
    def grade_submission(mongo, submission_id, score, graded_by):
        mongo.db.exam_submissions.update_one(
            {'_id': ObjectId(submission_id)},
            {'$set': {
                'status': 'graded',
                'score': int(score),
                'graded_at': datetime.utcnow(),
                'graded_by': graded_by
            }}
        )
        submission = mongo.db.exam_submissions.find_one({'_id': ObjectId(submission_id)})
        if int(score) >= 70:
            mongo.db.users.update_one(
                {'_id': ObjectId(submission['user_id'])},
                {'$set': {'exam_passed': True, 'python_unlocked': True}}
            )


class Progress:
    @staticmethod
    def get_user_progress(mongo, user_id, course_id):
        progress = mongo.db.progress.find_one({'user_id': user_id, 'course_id': course_id})
        if not progress:
            return {'completed': [], 'total': 0, 'percentage': 0}
        return progress

    @staticmethod
    def mark_complete(mongo, user_id, course_id, lesson_id):
        mongo.db.progress.update_one(
            {'user_id': user_id, 'course_id': course_id},
            {'$addToSet': {'completed': lesson_id},
             '$setOnInsert': {'user_id': user_id, 'course_id': course_id}},
            upsert=True
        )
        progress = mongo.db.progress.find_one({'user_id': user_id, 'course_id': course_id})
        total = mongo.db.lessons.count_documents({'course_id': course_id})
        completed_count = len(progress.get('completed', []))
        percentage = round((completed_count / total) * 100) if total > 0 else 0
        mongo.db.progress.update_one(
            {'user_id': user_id, 'course_id': course_id},
            {'$set': {'percentage': percentage, 'total': total}}
        )
        if course_id == 'batch-scripting':
            mongo.db.users.update_one(
                {'_id': ObjectId(user_id)},
                {'$set': {'batch_progress': percentage}}
            )
        elif course_id == 'python-programming':
            mongo.db.users.update_one(
                {'_id': ObjectId(user_id)},
                {'$set': {'python_progress': percentage}}
            )
        return percentage

    @staticmethod
    def is_completed(mongo, user_id, course_id, lesson_id):
        progress = mongo.db.progress.find_one({'user_id': user_id, 'course_id': course_id})
        if progress and lesson_id in progress.get('completed', []):
            return True
        return False


class DailyActivity:
    @staticmethod
    def log(mongo, user_id, action, details=None):
        mongo.db.daily_activity.insert_one({
            'user_id': user_id,
            'action': action,
            'details': details or {},
            'timestamp': datetime.utcnow(),
            'date': datetime.utcnow().strftime('%Y-%m-%d')
        })

    @staticmethod
    def get_today(mongo):
        today = datetime.utcnow().strftime('%Y-%m-%d')
        return list(mongo.db.daily_activity.find({'date': today}).sort('timestamp', -1))

    @staticmethod
    def get_today_summary(mongo):
        today = datetime.utcnow().strftime('%Y-%m-%d')
        pipeline = [
            {'$match': {'date': today}},
            {'$group': {
                '_id': '$action',
                'count': {'$sum': 1}
            }}
        ]
        return list(mongo.db.daily_activity.aggregate(pipeline))

    @staticmethod
    def get_user_report(mongo, user_id, days=7):
        from datetime import timedelta
        since = datetime.utcnow() - timedelta(days=days)
        return list(mongo.db.daily_activity.find({
            'user_id': user_id,
            'timestamp': {'$gte': since}
        }).sort('timestamp', -1))


class Settings:
    @staticmethod
    def get(mongo, key):
        setting = mongo.db.settings.find_one({'key': key})
        return setting.get('value') if setting else None

    @staticmethod
    def set(mongo, key, value):
        mongo.db.settings.update_one(
            {'key': key},
            {'$set': {'value': value, 'updated_at': datetime.utcnow()}},
            upsert=True
        )

    @staticmethod
    def get_all_settings(mongo):
        return {s['key']: s['value'] for s in mongo.db.settings.find()}

    @staticmethod
    def seed_defaults(mongo):
        defaults = {
            'site_name': 'Harsha Bhai Learning - Programmar',
            'site_tagline': 'Master Batch Scripting & Beyond',
            'pass_percentage': '70',
            'exam_time_minutes': '60',
            'certificate_price': '₹999',
            'python_course_content': 'Python basics, OOP, file handling, automation',
            'admin_message': 'Welcome to Harsha Bhai Learning!',
            'daily_update': '',
            'featured_course': 'batch-scripting',
            'maintenance_mode': 'false',
            'allow_registration': 'true',
            'max_tab_switches': '3',
            'require_fullscreen': 'true',
            'plan_mode': 'false',
            'best_video_id': '',
            'plan_price': '₹499',
            'contact_email': 'admin@harshabhai.in'
        }
        for key, value in defaults.items():
            existing = mongo.db.settings.find_one({'key': key})
            if not existing:
                mongo.db.settings.insert_one({'key': key, 'value': value, 'updated_at': datetime.utcnow()})


class StudentAccess:
    @staticmethod
    def get_access(mongo, user_id):
        """Get or create access document for a student."""
        access = mongo.db.student_access.find_one({'user_id': user_id})
        if not access:
            access = {
                'user_id': user_id,
                'unlocked_lessons': [],
                'unlocked_exams': [],
                'passed_quizzes': [],
                'quiz_scores': {},
                'created_at': datetime.utcnow()
            }
            mongo.db.student_access.insert_one(access)
        return access

    @staticmethod
    def is_lesson_unlocked(mongo, user_id, lesson_id):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        return access and lesson_id in access.get('unlocked_lessons', [])

    @staticmethod
    def is_exam_unlocked(mongo, user_id, set_number):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        return access and int(set_number) in access.get('unlocked_exams', [])

    @staticmethod
    def toggle_lesson(mongo, user_id, lesson_id):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        if not access:
            StudentAccess.get_access(mongo, user_id)
            access = mongo.db.student_access.find_one({'user_id': user_id})
        unlocked = access.get('unlocked_lessons', [])
        if lesson_id in unlocked:
            mongo.db.student_access.update_one({'user_id': user_id}, {'$pull': {'unlocked_lessons': lesson_id}})
            return False
        else:
            mongo.db.student_access.update_one({'user_id': user_id}, {'$addToSet': {'unlocked_lessons': lesson_id}})
            return True

    @staticmethod
    def toggle_exam(mongo, user_id, set_number):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        if not access:
            StudentAccess.get_access(mongo, user_id)
            access = mongo.db.student_access.find_one({'user_id': user_id})
        unlocked = access.get('unlocked_exams', [])
        sn = int(set_number)
        if sn in unlocked:
            mongo.db.student_access.update_one({'user_id': user_id}, {'$pull': {'unlocked_exams': sn}})
            return False
        else:
            mongo.db.student_access.update_one({'user_id': user_id}, {'$addToSet': {'unlocked_exams': sn}})
            return True

    @staticmethod
    def unlock_all_lessons(mongo, user_id):
        lessons = list(mongo.db.lessons.find({'course_slug': 'batch-scripting'}))
        lesson_ids = [str(l['_id']) for l in lessons]
        mongo.db.student_access.update_one(
            {'user_id': user_id},
            {'$addToSet': {'unlocked_lessons': {'$each': lesson_ids}}},
            upsert=True
        )

    @staticmethod
    def reset_all_lessons(mongo, user_id):
        mongo.db.student_access.update_one(
            {'user_id': user_id},
            {'$set': {'unlocked_lessons': [], 'passed_quizzes': [], 'quiz_scores': {}}}
        )

    @staticmethod
    def mark_quiz_passed(mongo, user_id, lesson_id, score, total):
        passed = score >= (total * 0.7)
        mongo.db.student_access.update_one(
            {'user_id': user_id},
            {
                '$addToSet': {'passed_quizzes': lesson_id},
                '$set': {f'quiz_scores.{lesson_id}': {'score': score, 'total': total, 'passed': passed}}
            },
            upsert=True
        )
        return passed

    @staticmethod
    def has_passed_quiz(mongo, user_id, lesson_id):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        if access:
            scores = access.get('quiz_scores', {})
            lesson_data = scores.get(lesson_id, {})
            return lesson_data.get('passed', False)
        return False

    @staticmethod
    def get_quiz_score(mongo, user_id, lesson_id):
        access = mongo.db.student_access.find_one({'user_id': user_id})
        if access:
            scores = access.get('quiz_scores', {})
            return scores.get(lesson_id, {})
        return {}


class LessonQuiz:
    @staticmethod
    def get_quiz(mongo, lesson_id):
        return mongo.db.lesson_quizzes.find_one({'lesson_id': lesson_id})

    @staticmethod
    def create_quiz(mongo, lesson_id, questions):
        existing = LessonQuiz.get_quiz(mongo, lesson_id)
        if existing:
            mongo.db.lesson_quizzes.update_one(
                {'lesson_id': lesson_id},
                {'$set': {'questions': questions, 'total_points': sum(q.get('points', 2) for q in questions)}}
            )
        else:
            mongo.db.lesson_quizzes.insert_one({
                'lesson_id': lesson_id,
                'questions': questions,
                'total_points': sum(q.get('points', 2) for q in questions),
                'created_at': datetime.utcnow()
            })

    @staticmethod
    def delete_quiz(mongo, lesson_id):
        mongo.db.lesson_quizzes.delete_one({'lesson_id': lesson_id})

    @staticmethod
    def seed_all_quizzes(mongo):
        if mongo.db.lesson_quizzes.count_documents({}) > 0:
            return
        from seed_quiz_data import QUIZZES
        for qdata in QUIZZES:
            existing = mongo.db.lesson_quizzes.find_one({'lesson_id': qdata['lesson_id']})
            if not existing:
                qdata['created_at'] = datetime.utcnow()
                mongo.db.lesson_quizzes.insert_one(qdata)
        print(f"  [seed] {len(QUIZZES)} lesson quizzes seeded")


class QuizAttempt:
    @staticmethod
    def submit(mongo, user_id, lesson_id, answers, score, total):
        passed = score >= (total * 0.7)
        attempt = {
            'user_id': user_id,
            'lesson_id': lesson_id,
            'answers': answers,
            'score': score,
            'total': total,
            'percentage': round((score / total) * 100) if total > 0 else 0,
            'passed': passed,
            'submitted_at': datetime.utcnow()
        }
        mongo.db.quiz_attempts.insert_one(attempt)
        StudentAccess.mark_quiz_passed(mongo, user_id, lesson_id, score, total)
        return attempt

    @staticmethod
    def get_user_attempt(mongo, user_id, lesson_id):
        if mongo.db.quiz_attempts.count_documents({'user_id': user_id, 'lesson_id': lesson_id}) > 0:
            return mongo.db.quiz_attempts.find(
                {'user_id': user_id, 'lesson_id': lesson_id}
            ).sort('submitted_at', -1).limit(1).next()
        return None

    @staticmethod
    def get_user_all_attempts(mongo, user_id):
        return list(mongo.db.quiz_attempts.find({'user_id': user_id}).sort('submitted_at', -1))

    @staticmethod
    def get_all_for_lesson(mongo, lesson_id):
        return list(mongo.db.quiz_attempts.find({'lesson_id': lesson_id}).sort('submitted_at', -1))

    @staticmethod
    def get_all(mongo):
        return list(mongo.db.quiz_attempts.find().sort('submitted_at', -1))
