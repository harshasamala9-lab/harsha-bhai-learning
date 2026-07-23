import os
import json
import uuid
import re as _re
import jwt
from datetime import datetime, timedelta
from bson.objectid import ObjectId
from dotenv import load_dotenv

from flask import (Flask, render_template, redirect, url_for, request,
                   flash, jsonify, session, send_from_directory, abort)
from werkzeug.utils import secure_filename
from flask_login import (login_user, logout_user, login_required,
                         current_user, LoginManager)

from config import Config
from extensions import (mongo, login_manager, limiter, csrf, socketio, cors,
                        get_db, close_db)
from models import (User, Course, Lesson, Exam, Progress, DailyActivity, Settings,
                    StudentAccess, LessonQuiz, QuizAttempt)

load_dotenv()

def _auto_seed(mongo):
    try:
        if mongo.db.courses.count_documents({}) == 0:
            print("  [seed] Courses...")
            Course.seed_courses(mongo)
        if mongo.db.lessons.count_documents({}) == 0:
            print("  [seed] Lessons...")
            from seed_data import BATCH_LESSONS, SHELL_LESSONS
            for course_slug, lessons in [('batch-scripting', BATCH_LESSONS), ('shell-scripting', SHELL_LESSONS)]:
                course = Course.get_by_slug(mongo, course_slug)
                if course:
                    cid = str(course['_id'])
                    for lesson in lessons:
                        lesson['course_id'] = cid
                        lesson['course_slug'] = course_slug
                        lesson['created_at'] = datetime.utcnow()
                    mongo.db.lessons.insert_many(lessons)
                    mongo.db.courses.update_one({'_id': course['_id']}, {'$set': {'total_lessons': len(lessons)}})
                    print(f"  [seed] {course_slug}: {len(lessons)} lessons")
        if mongo.db.exam_sets.count_documents({}) == 0:
            print("  [seed] Exams...")
            Exam.seed_exams(mongo)
        if mongo.db.settings.count_documents({}) == 0:
            print("  [seed] Settings...")
            Settings.seed_defaults(mongo)
        if mongo.db.lesson_quizzes.count_documents({}) == 0:
            print("  [seed] Quizzes...")
            LessonQuiz.seed_all_quizzes(mongo)
        users_count = mongo.db.users.count_documents({})
        if users_count == 0:
            print("  [seed] Admin user...")
            User.create_user(mongo, 'harsha_bhai', 'admin@harshabhai.in', 'Admin@123')
            mongo.db.users.update_one({'username': 'harsha_bhai'}, {'$set': {'role': 'admin', 'is_premium': True}})
        student_count = mongo.db.users.count_documents({'role': {'$ne': 'admin'}})
        if student_count == 0:
            print("  [seed] Demo student...")
            uid = User.create_user(mongo, 'student1', 'student1@test.com', 'Student@123')
            if uid:
                StudentAccess.get_access(mongo, uid)
        print(f"  [OK] DB ready ({mongo.db.courses.count_documents({})} courses, {mongo.db.lessons.count_documents({})} lessons, {mongo.db.lesson_quizzes.count_documents({})} quizzes, {mongo.db.exam_sets.count_documents({})} exam sets)")
    except Exception as e:
        print(f"  [!] Auto-seed warning: {e}")


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    mongo.init_app(app)

    _explicit_mongo = os.getenv('MONGO_URI')
    if _explicit_mongo:
        try:
            from pymongo import MongoClient
            test = MongoClient(_explicit_mongo, serverSelectionTimeoutMS=1500)
            test.admin.command('ping')
            test.close()
            mongo.db = mongo.cx[_explicit_mongo.rsplit('/', 1)[-1]]
            print("  [OK] MongoDB: " + _explicit_mongo[:50] + "...")
        except Exception as e:
            print("  [!] MongoDB unavailable, using built-in database")
            fallback_db = get_db(app)
            mongo.db = fallback_db
    else:
        print("  [OK] Built-in database (mongomock + JSON persistence)")
        fallback_db = get_db(app)
        mongo.db = fallback_db

    with app.app_context():
        _auto_seed(mongo)

    cors.init_app(app)
    socketio.init_app(app, cors_allowed_origins="*", async_mode='threading')
    login_manager.init_app(app)
    login_manager.login_view = 'auth_login'
    login_manager.login_message_category = 'warning'
    limiter.init_app(app)

    app.config['UPLOAD_FOLDER'] = Config.UPLOAD_FOLDER
    import os as _os
    try:
        _os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    except OSError:
        app.config['UPLOAD_FOLDER'] = '/tmp/uploads'
        _os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    @app.teardown_appcontext
    def shutdown_db(exception=None):
        close_db()

    @login_manager.user_loader
    def load_user(user_id):
        return User.get_by_id(mongo, user_id)

    @app.context_processor
    def inject_settings():
        settings = Settings.get_all_settings(mongo)
        return dict(settings=settings)

    @app.context_processor
    def inject_year():
        return dict(current_year=datetime.utcnow().year)

    @app.after_request
    def security_headers(response):
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        response.headers['X-XSS-Protection'] = '1; mode=block'
        response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        response.headers['Permissions-Policy'] = 'camera=(), microphone=(), geolocation=()'
        if not app.debug:
            response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        return response

    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403

    @app.errorhandler(500)
    def server_error(e):
        return render_template('errors/500.html'), 500

    return app

app = create_app()

ALLOWED_EXTENSIONS = {'pdf', 'docx', 'doc', 'txt', 'zip', 'rar', 'png', 'jpg', 'jpeg'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def sanitize_input(text):
    if text is None:
        return ''
    return _re.sub(r'[<>&\'"]', '', str(text).strip())

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin():
            abort(403)
        if current_user.username != 'harsha_bhai':
            abort(403)
        return f(*args, **kwargs)
    return decorated_function

# ═══════════════════ AUTH ROUTES ═══════════════════

@app.route('/login', methods=['GET', 'POST'])
@limiter.limit("10 per minute")
def auth_login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        username = sanitize_input(request.form.get('username', ''))
        password = request.form.get('password', '')
        if not username or not password:
            flash('Username and password required.', 'danger')
            return render_template('auth/login.html')
        user = User.verify_password(mongo, username, password)
        if user:
            if not user.is_active():
                flash('Your account has been disabled. Contact admin.', 'danger')
                return render_template('auth/login.html')
            login_user(user, remember=True)
            session.permanent = True
            next_page = request.args.get('next')
            if next_page and not next_page.startswith('/'):
                next_page = None
            DailyActivity.log(mongo, user.id, 'login', {'username': user.username})
            if user.is_admin():
                return redirect(url_for('admin_dashboard'))
            return redirect(next_page or url_for('dashboard'))
        flash('Invalid username/email or password.', 'danger')
    return render_template('auth/login.html')

@app.route('/logout')
@login_required
def auth_logout():
    DailyActivity.log(mongo, current_user.id, 'logout', {'username': current_user.username})
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth_login'))

# ═══════════════════ MAIN ROUTES ═══════════════════

@app.route('/')
def index():
    courses = Course.get_all(mongo)
    return render_template('index.html', courses=courses)

@app.route('/dashboard')
@login_required
def dashboard():
    courses = Course.get_all(mongo)
    user_progress = {}
    user_id = current_user.id
    for course in courses:
        slug = course['slug']
        course_id = str(course['_id'])
        if course['slug'] == 'batch-scripting' or current_user.is_admin():
            progress = Progress.get_user_progress(mongo, user_id, course_id)
            user_progress[slug] = progress.get('percentage', 0)
    accessible = [c for c in courses if c['slug'] == 'batch-scripting' or c['slug'] == 'python-programming']
    recent_activity = DailyActivity.get_user_report(mongo, user_id, 7)
    submissions = Exam.get_user_submissions(mongo, user_id)
    access = StudentAccess.get_access(mongo, user_id)
    quiz_attempts = QuizAttempt.get_user_all_attempts(mongo, user_id)
    unlocked_count = len(access.get('unlocked_lessons', []))
    passed_count = len(access.get('passed_quizzes', []))
    return render_template('dashboard.html', courses=accessible,
                         user_progress=user_progress,
                         recent_activity=recent_activity,
                         submissions=submissions,
                         access=access,
                         unlocked_count=unlocked_count,
                         passed_count=passed_count,
                         quiz_attempts=quiz_attempts)

@app.route('/profile')
@login_required
def profile():
    return render_template('auth/profile.html')

@app.route('/profile/update', methods=['POST'])
@login_required
def profile_update():
    email = request.form.get('email', '').strip()
    if email:
        mongo.db.users.update_one({'_id': ObjectId(current_user.id)}, {'$set': {'email': email}})
        flash('Profile updated!', 'success')
    return redirect(url_for('profile'))

# ═══════════════════ COURSE ROUTES ═══════════════════

@app.route('/courses')
@login_required
def course_list():
    courses = [c for c in Course.get_all(mongo) if c['slug'] == 'batch-scripting']
    user_progress = {}
    for course in courses:
        course_id = str(course['_id'])
        progress = Progress.get_user_progress(mongo, current_user.id, course_id)
        user_progress[course['slug']] = progress.get('percentage', 0)
    return render_template('courses/list.html', courses=courses, user_progress=user_progress)

@app.route('/courses/<slug>')
@login_required
def course_view(slug):
    course = Course.get_by_slug(mongo, slug)
    if not course:
        abort(404)
    if slug == 'python-programming':
        flash('Python course is coming soon! Contact admin for updates.', 'info')
        return redirect(url_for('course_list'))
    course_id = str(course['_id'])
    all_lessons = Lesson.get_by_course(mongo, course_id)
    access = StudentAccess.get_access(mongo, current_user.id)
    unlocked = access.get('unlocked_lessons', [])
    lessons = [l for l in all_lessons if str(l['_id']) in unlocked]
    progress = Progress.get_user_progress(mongo, current_user.id, course_id)
    modules = Lesson.get_modules(mongo, course_id)
    return render_template('courses/view.html', course=course, lessons=lessons,
                         progress=progress, modules=modules, access=access,
                         unlocked_ids=unlocked)

@app.route('/courses/<slug>/lesson/<lesson_id>')
@login_required
def lesson_view(slug, lesson_id):
    course = Course.get_by_slug(mongo, slug)
    if not course:
        abort(404)
    lesson = Lesson.get_by_id(mongo, lesson_id)
    if not lesson:
        abort(404)
    if not StudentAccess.is_lesson_unlocked(mongo, current_user.id, lesson_id) and not current_user.is_admin():
        flash('This lesson is locked. Contact admin to unlock.', 'warning')
        return redirect(url_for('course_view', slug=slug))
    course_id = str(course['_id'])
    completed = Progress.is_completed(mongo, current_user.id, course_id, lesson_id)
    quiz = LessonQuiz.get_quiz(mongo, lesson_id)
    quiz_passed = StudentAccess.has_passed_quiz(mongo, current_user.id, lesson_id)
    quiz_score = StudentAccess.get_quiz_score(mongo, current_user.id, lesson_id)
    lessons = Lesson.get_by_course(mongo, course_id)
    current_idx = None
    prev_lesson = None
    next_lesson = None
    access = StudentAccess.get_access(mongo, current_user.id)
    unlocked = access.get('unlocked_lessons', [])
    for i, l in enumerate(lessons):
        if str(l['_id']) == lesson_id:
            current_idx = i
            break
    if current_idx is not None:
        for i in range(current_idx - 1, -1, -1):
            if str(lessons[i]['_id']) in unlocked:
                prev_lesson = lessons[i]
                break
        for i in range(current_idx + 1, len(lessons)):
            if str(lessons[i]['_id']) in unlocked:
                next_lesson = lessons[i]
                break
    return render_template('courses/lesson.html', course=course, lesson=lesson,
                         completed=completed, prev_lesson=prev_lesson, next_lesson=next_lesson,
                         quiz=quiz, quiz_passed=quiz_passed, quiz_score=quiz_score,
                         access=access, unlocked_ids=unlocked)

@app.route('/courses/<slug>/lesson/<lesson_id>/complete', methods=['POST'])
@login_required
def lesson_complete(slug, lesson_id):
    course = Course.get_by_slug(mongo, slug)
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    course_id = str(course['_id'])
    percentage = Progress.mark_complete(mongo, current_user.id, course_id, lesson_id)
    DailyActivity.log(mongo, current_user.id, 'lesson_completed',
                     {'lesson_id': lesson_id, 'course': slug, 'progress': percentage})
    return jsonify({'success': True, 'progress': percentage})

# ═══════════════════ QUIZ ROUTES ═══════════════════

@app.route('/courses/<slug>/lesson/<lesson_id>/quiz', methods=['GET', 'POST'])
@login_required
def lesson_quiz(slug, lesson_id):
    if not StudentAccess.is_lesson_unlocked(mongo, current_user.id, lesson_id) and not current_user.is_admin():
        flash('Lesson not unlocked.', 'warning')
        return redirect(url_for('course_view', slug=slug))
    lesson = Lesson.get_by_id(mongo, lesson_id)
    if not lesson:
        abort(404)
    quiz = LessonQuiz.get_quiz(mongo, lesson_id)
    if not quiz:
        flash('No quiz available for this lesson.', 'info')
        return redirect(url_for('lesson_view', slug=slug, lesson_id=lesson_id))
    
    if request.method == 'POST':
        answers = {}
        score = 0
        for q in quiz.get('questions', []):
            qid = str(q['id'])
            ans = request.form.get(f'q_{qid}')
            if ans is not None:
                answers[qid] = int(ans)
                if int(ans) == q['correct']:
                    score += q.get('points', 2)
        total = quiz.get('total_points', 10)
        attempt = QuizAttempt.submit(mongo, current_user.id, lesson_id, answers, score, total)
        DailyActivity.log(mongo, current_user.id, 'quiz_submitted',
                         {'lesson_id': lesson_id, 'score': score, 'total': total, 'passed': attempt['passed']})
        return render_template('courses/quiz_result.html', lesson=lesson, attempt=attempt,
                             quiz=quiz, answers=answers)
    
    return render_template('courses/quiz.html', lesson=lesson, quiz=quiz)

# ═══════════════════ EXAM ROUTES ═══════════════════

@app.route('/exam')
@login_required
def exam_list():
    exam_sets = Exam.get_all_sets(mongo)
    submissions = Exam.get_user_submissions(mongo, current_user.id)
    access = StudentAccess.get_access(mongo, current_user.id)
    unlocked_exams = access.get('unlocked_exams', [])
    submitted_sets = [s['set_number'] for s in submissions]
    return render_template('exam/list.html', exam_sets=exam_sets,
                         submitted_sets=submitted_sets, submissions=submissions,
                         unlocked_exams=unlocked_exams)

@app.route('/exam/<int:set_number>')
@login_required
def exam_take(set_number):
    if not StudentAccess.is_exam_unlocked(mongo, current_user.id, set_number) and not current_user.is_admin():
        flash('This exam set is locked. Contact admin to unlock.', 'warning')
        return redirect(url_for('exam_list'))
    exam_set = Exam.get_set(mongo, set_number)
    if not exam_set:
        abort(404)
    submissions = Exam.get_user_submissions(mongo, current_user.id)
    if any(s['set_number'] == set_number and s['status'] != 'invalidated' for s in submissions):
        flash('You have already submitted this exam set!', 'warning')
        return redirect(url_for('exam_list'))
    return render_template('exam/take.html', exam_set=exam_set)

@app.route('/exam/<int:set_number>/submit', methods=['POST'])
@login_required
def exam_submit(set_number):
    exam_set = Exam.get_set(mongo, set_number)
    if not exam_set:
        return jsonify({'error': 'Exam set not found'}), 404
    answers = {}
    for i, q in enumerate(exam_set.get('questions', [])):
        answer = request.form.get(f'answer_{i}', '').strip()
        if answer:
            answers[str(i)] = answer
    file_path = None
    file_name = None
    if 'answer_file' in request.files:
        file = request.files['answer_file']
        if file and file.filename and allowed_file(file.filename):
            ext = file.filename.rsplit('.', 1)[1].lower()
            file_name = f"{current_user.id}_set{set_number}_{uuid.uuid4().hex}.{ext}"
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file_name)
            file.save(file_path)
    tab_switches = request.form.get('tab_switches', 0, type=int)
    fullscreen_exits = request.form.get('fullscreen_exits', 0, type=int)
    time_taken = request.form.get('time_taken', 0, type=int)
    submission_id = Exam.create_submission(
        mongo, current_user.id, set_number, answers,
        file_path=file_path, file_name=file_name
    )
    mongo.db.exam_submissions.update_one(
        {'_id': ObjectId(submission_id)},
        {'$set': {'tab_switches': tab_switches, 'fullscreen_exits': fullscreen_exits, 'time_taken': time_taken}}
    )
    DailyActivity.log(mongo, current_user.id, 'exam_submitted',
                     {'set_number': set_number, 'tab_switches': tab_switches})
    flash('Exam submitted successfully! Awaiting admin review.', 'success')
    return redirect(url_for('exam_list'))

# ═══════════════════ CODE LAB ROUTES ═══════════════════

@app.route('/lab')
@login_required
def code_lab():
    return render_template('lab.html')

@app.route('/api/execute', methods=['POST'])
@login_required
def code_execute():
    data = request.get_json()
    code = data.get('code', '')
    language = data.get('language', 'batch')
    if not code.strip():
        return jsonify({'output': 'No code provided.', 'error': True}), 400
    from services.sandbox import execute_code
    result = execute_code(code, language)
    DailyActivity.log(mongo, current_user.id, 'code_executed',
                     {'language': language, 'length': len(code)})
    return jsonify(result)

@app.route('/api/submit-code', methods=['POST'])
@login_required
def code_submit():
    data = request.get_json()
    code = data.get('code', '')
    language = data.get('language', 'batch')
    lesson_id = data.get('lesson_id', '')
    if not code.strip():
        return jsonify({'error': 'No code to submit'}), 400
    submission = {
        'user_id': current_user.id,
        'username': current_user.username,
        'code': code,
        'language': language,
        'lesson_id': lesson_id,
        'submitted_at': datetime.utcnow(),
        'reviewed': False
    }
    mongo.db.code_submissions.insert_one(submission)
    DailyActivity.log(mongo, current_user.id, 'code_submitted',
                     {'language': language, 'lesson_id': lesson_id})
    return jsonify({'success': True, 'message': 'Code submitted for review!'})

# ═══════════════════ ADMIN ROUTES ═══════════════════

@app.route('/admin')
@login_required
@admin_required
def admin_dashboard():
    total_users = mongo.db.users.count_documents({'role': 'user'})
    active_today = len(set(a['user_id'] for a in DailyActivity.get_today(mongo) if a.get('user_id')))
    pending_exams = mongo.db.exam_submissions.count_documents({'status': 'pending'})
    total_submissions = mongo.db.exam_submissions.count_documents({})
    total_quizzes_taken = mongo.db.quiz_attempts.count_documents({})
    today_activity = DailyActivity.get_today_summary(mongo)
    recent_users = list(mongo.db.users.find({'role': 'user'}).sort('created_at', -1).limit(10))
    recent_submissions = list(mongo.db.exam_submissions.find().sort('submitted_at', -1).limit(10))
    return render_template('admin/dashboard.html',
                         total_users=total_users, active_today=active_today,
                         pending_exams=pending_exams, total_submissions=total_submissions,
                         total_quizzes_taken=total_quizzes_taken,
                         today_activity=today_activity, recent_users=recent_users,
                         recent_submissions=recent_submissions)

@app.route('/admin/users')
@login_required
@admin_required
def admin_users():
    users = list(mongo.db.users.find({'role': 'user'}).sort('created_at', -1))
    return render_template('admin/users.html', users=users)

@app.route('/admin/users/toggle/<user_id>', methods=['POST'])
@login_required
@admin_required
def admin_toggle_user(user_id):
    user = mongo.db.users.find_one({'_id': ObjectId(user_id)})
    if user:
        new_status = not user.get('is_active', True)
        mongo.db.users.update_one({'_id': ObjectId(user_id)}, {'$set': {'is_active': new_status}})
        flash(f"User {'enabled' if new_status else 'disabled'}!", 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/users/premium/<user_id>', methods=['POST'])
@login_required
@admin_required
def admin_toggle_premium(user_id):
    user = mongo.db.users.find_one({'_id': ObjectId(user_id)})
    if user:
        new_status = not user.get('is_premium', False)
        mongo.db.users.update_one({'_id': ObjectId(user_id)}, {'$set': {'is_premium': new_status}})
        flash(f"Premium {'enabled' if new_status else 'disabled'}!", 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/users/reset-password/<user_id>', methods=['POST'])
@login_required
@admin_required
def admin_reset_password(user_id):
    import bcrypt
    new_pass = 'reset@123'
    hashed = bcrypt.hashpw(new_pass.encode('utf-8'), bcrypt.gensalt())
    mongo.db.users.update_one({'_id': ObjectId(user_id)}, {'$set': {'password': hashed}})
    flash(f'Password reset to: {new_pass}', 'info')
    return redirect(url_for('admin_users'))

# ═══════════════════ ADMIN: STUDENT ACCESS CONTROL ═══════════════════

@app.route('/admin/students/<user_id>/access')
@login_required
@admin_required
def admin_student_access(user_id):
    student = mongo.db.users.find_one({'_id': ObjectId(user_id)})
    if not student:
        abort(404)
    lessons = list(mongo.db.lessons.find({'course_slug': 'batch-scripting'}).sort('order', 1))
    modules = Lesson.get_modules(mongo, lessons[0]['course_id'] if lessons else '')
    access = StudentAccess.get_access(mongo, user_id)
    quiz_data = access.get('quiz_scores', {})
    return render_template('admin/student_access.html', student=student,
                         lessons=lessons, modules=modules, access=access,
                         quiz_data=quiz_data)

@app.route('/admin/students/<user_id>/lessons/<lesson_id>/toggle', methods=['POST'])
@login_required
@admin_required
def admin_toggle_lesson_access(user_id, lesson_id):
    unlocked = StudentAccess.toggle_lesson(mongo, user_id, lesson_id)
    flash(f"Lesson {'unlocked' if unlocked else 'locked'}!", 'success')
    return redirect(url_for('admin_student_access', user_id=user_id))

@app.route('/admin/students/<user_id>/exams/<int:set_number>/toggle', methods=['POST'])
@login_required
@admin_required
def admin_toggle_exam_access(user_id, set_number):
    unlocked = StudentAccess.toggle_exam(mongo, user_id, set_number)
    flash(f"Exam set {set_number} {'unlocked' if unlocked else 'locked'}!", 'success')
    return redirect(url_for('admin_student_access', user_id=user_id))

@app.route('/admin/students/<user_id>/unlock-all', methods=['POST'])
@login_required
@admin_required
def admin_unlock_all(user_id):
    StudentAccess.unlock_all_lessons(mongo, user_id)
    flash('All lessons unlocked!', 'success')
    return redirect(url_for('admin_student_access', user_id=user_id))

@app.route('/admin/students/<user_id>/lock-all', methods=['POST'])
@login_required
@admin_required
def admin_lock_all(user_id):
    StudentAccess.reset_all_lessons(mongo, user_id)
    flash('All lessons locked!', 'success')
    return redirect(url_for('admin_student_access', user_id=user_id))

@app.route('/admin/students/<user_id>/python/toggle', methods=['POST'])
@login_required
@admin_required
def admin_toggle_python(user_id):
    user = mongo.db.users.find_one({'_id': ObjectId(user_id)})
    if user:
        new = not user.get('python_unlocked', False)
        mongo.db.users.update_one({'_id': ObjectId(user_id)}, {'$set': {'python_unlocked': new}})
        flash(f"Python {'unlocked' if new else 'locked'}!", 'success')
    return redirect(url_for('admin_student_access', user_id=user_id))

# ═══════════════════ ADMIN: QUIZ MANAGEMENT ═══════════════════

@app.route('/admin/lessons/<lesson_id>/quiz', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_lesson_quiz(lesson_id):
    lesson = Lesson.get_by_id(mongo, lesson_id)
    if not lesson:
        abort(404)
    if request.method == 'POST':
        questions = []
        qcount = int(request.form.get('question_count', 5))
        for i in range(qcount):
            q_text = request.form.get(f'q_{i}_text', '').strip()
            if q_text:
                opts = [request.form.get(f'q_{i}_opt_{j}', '').strip() for j in range(4)]
                correct = int(request.form.get(f'q_{i}_correct', 0))
                points = int(request.form.get(f'q_{i}_points', 2))
                questions.append({
                    'id': i + 1,
                    'question': q_text,
                    'options': opts,
                    'correct': correct,
                    'points': points
                })
        if questions:
            LessonQuiz.create_quiz(mongo, lesson_id, questions)
            flash('Quiz saved!', 'success')
        else:
            flash('No questions provided.', 'danger')
        return redirect(url_for('admin_lesson_quiz', lesson_id=lesson_id))
    quiz = LessonQuiz.get_quiz(mongo, lesson_id)
    return render_template('admin/lesson_quiz.html', lesson=lesson, quiz=quiz)

@app.route('/admin/quiz-results')
@login_required
@admin_required
def admin_quiz_results():
    attempts = QuizAttempt.get_all(mongo)
    # Enrich with usernames and lesson titles
    for a in attempts:
        u = mongo.db.users.find_one({'_id': ObjectId(a['user_id'])})
        a['username'] = u['username'] if u else 'Unknown'
        l = Lesson.get_by_id(mongo, a['lesson_id'])
        a['lesson_title'] = l['title'] if l else 'Unknown'
    return render_template('admin/quiz_results.html', attempts=attempts)

# ═══════════════════ ADMIN: EXISTING ROUTES ═══════════════════

@app.route('/admin/exams')
@login_required
@admin_required
def admin_exams():
    status_filter = request.args.get('status', 'pending')
    submissions = Exam.get_submissions(mongo, status=status_filter if status_filter != 'all' else None)
    return render_template('admin/exams.html', submissions=submissions, current_status=status_filter)

@app.route('/admin/exams/grade/<submission_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_grade_exam(submission_id):
    submission = Exam.get_submission(mongo, submission_id)
    if not submission:
        abort(404)
    exam_set = Exam.get_set(mongo, submission['set_number'])
    if request.method == 'POST':
        scores = {}
        for key, value in request.form.items():
            if key.startswith('q_'):
                scores[key] = int(value)
        total_score = sum(scores.values()) if scores else 0
        percentage = round((total_score / 100) * 100)
        mongo.db.exam_submissions.update_one(
            {'_id': ObjectId(submission_id)},
            {'$set': {
                'status': 'graded',
                'score': total_score,
                'percentage': percentage,
                'question_scores': scores,
                'graded_at': datetime.utcnow(),
                'graded_by': current_user.username
            }}
        )
        if percentage >= 70:
            user = mongo.db.users.find_one({'_id': ObjectId(submission['user_id'])})
            if user:
                mongo.db.users.update_one(
                    {'_id': ObjectId(submission['user_id'])},
                    {'$set': {'exam_passed': True, 'python_unlocked': True}}
                )
        flash(f'Exam graded! Score: {total_score}/100 ({percentage}%)', 'success')
        return redirect(url_for('admin_exams'))
    return render_template('admin/grade.html', submission=submission, exam_set=exam_set)

@app.route('/admin/exams/invalidate/<submission_id>', methods=['POST'])
@login_required
@admin_required
def admin_invalidate_exam(submission_id):
    mongo.db.exam_submissions.update_one(
        {'_id': ObjectId(submission_id)},
        {'$set': {'status': 'invalidated', 'graded_by': current_user.username, 'graded_at': datetime.utcnow()}}
    )
    flash('Exam invalidated.', 'danger')
    return redirect(url_for('admin_exams'))

@app.route('/admin/certificate/<user_id>', methods=['POST'])
@login_required
@admin_required
def admin_issue_certificate(user_id):
    mongo.db.users.update_one(
        {'_id': ObjectId(user_id)},
        {'$set': {'certificate_issued': True, 'is_premium': True}}
    )
    flash('Certificate issued and premium activated!', 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/settings', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_settings():
    if request.method == 'POST':
        for key, value in request.form.items():
            if key != 'csrf_token':
                Settings.set(mongo, key, value)
        flash('Settings updated!', 'success')
        return redirect(url_for('admin_settings'))
    settings = Settings.get_all_settings(mongo)
    return render_template('admin/settings.html', settings=settings)

@app.route('/admin/daily-update', methods=['POST'])
@login_required
@admin_required
def admin_daily_update():
    content = request.form.get('daily_content', '')
    title = request.form.get('update_title', 'Daily Update')
    Settings.set(mongo, 'daily_update_title', title)
    Settings.set(mongo, 'daily_update', content)
    Settings.set(mongo, 'daily_update_date', datetime.utcnow().strftime('%Y-%m-%d %H:%M'))
    flash('Daily update posted!', 'success')
    return redirect(url_for('admin_settings'))

@app.route('/admin/reports')
@login_required
@admin_required
def admin_reports():
    days = request.args.get('days', 7, type=int)
    users = list(mongo.db.users.find({'role': 'user'}).sort('created_at', -1))
    user_reports = []
    for user in users:
        uid = str(user['_id'])
        activity = DailyActivity.get_user_report(mongo, uid, days)
        last_login = user.get('last_login')
        lessons_done = len(activity)
        exams_taken = mongo.db.exam_submissions.count_documents({'user_id': uid})
        user_reports.append({
            'user': user,
            'activity_count': lessons_done,
            'last_login': last_login,
            'exams_taken': exams_taken,
            'progress': user.get('batch_progress', 0)
        })
    return render_template('admin/reports.html', user_reports=user_reports, days=days)

@app.route('/admin/content/python', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_python_content():
    if request.method == 'POST':
        content = request.form.get('python_content', '')
        title = request.form.get('python_title', 'Python Programming')
        Settings.set(mongo, 'python_course_title', title)
        Settings.set(mongo, 'python_course_content', content)
        flash('Python course content updated!', 'success')
        return redirect(url_for('admin_python_content'))
    content = Settings.get(mongo, 'python_course_content') or ''
    title = Settings.get(mongo, 'python_course_title') or 'Python Programming'
    return render_template('admin/python_content.html', content=content, title=title)

@app.route('/admin/videos')
@login_required
@admin_required
def admin_videos():
    videos = list(mongo.db.lessons.find({'course_slug': 'batch-scripting'}).sort('order', 1))
    return render_template('admin/videos.html', videos=videos)

# ═══════════════════ ADMIN: CREATE STUDENT ═══════════════════

@app.route('/admin/users/create', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_create_user():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        is_premium = 'is_premium' in request.form
        if not username or not email or not password:
            flash('All fields required.', 'danger')
            return render_template('admin/create_user.html')
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('admin/create_user.html')
        result = User.create_user(mongo, username, email, password)
        if result:
            if is_premium:
                mongo.db.users.update_one(
                    {'_id': ObjectId(result)},
                    {'$set': {'is_premium': True}}
                )
            StudentAccess.get_access(mongo, result)
            flash(f'Student "{username}" created!', 'success')
            return redirect(url_for('admin_users'))
        flash('Username or email already exists.', 'danger')
    return render_template('admin/create_user.html')

# ═══════════════════ ADMIN: LESSON CONTENT ═══════════════════

@app.route('/admin/lessons/<lesson_id>/content', methods=['GET', 'POST'])
@login_required
@admin_required
def admin_lesson_content(lesson_id):
    lesson = Lesson.get_by_id(mongo, lesson_id)
    if not lesson:
        flash('Lesson not found.', 'danger')
        return redirect(url_for('admin_videos'))
    if request.method == 'POST':
        if 'content_file' in request.files:
            file = request.files['content_file']
            if file and file.filename:
                filename = secure_filename(file.filename)
                lesson_folder = os.path.join(app.config['UPLOAD_FOLDER'], 'lessons', lesson_id)
                os.makedirs(lesson_folder, exist_ok=True)
                file_path = os.path.join(lesson_folder, filename)
                file.save(file_path)
                mongo.db.lessons.update_one(
                    {'_id': ObjectId(lesson_id)},
                    {'$set': {
                        'content_file': filename,
                        'content_file_path': f'lessons/{lesson_id}/{filename}',
                        'content_updated_at': datetime.utcnow()
                    }}
                )
                flash('Content file uploaded!', 'success')
        notes = request.form.get('lesson_notes', '')
        if notes is not None:
            mongo.db.lessons.update_one(
                {'_id': ObjectId(lesson_id)},
                {'$set': {'lesson_notes': notes, 'content_updated_at': datetime.utcnow()}}
            )
            flash('Lesson notes updated!', 'success')
        return redirect(url_for('admin_lesson_content', lesson_id=lesson_id))
    return render_template('admin/lesson_content.html', lesson=lesson)

@app.route('/admin/lessons/<lesson_id>/content/delete', methods=['POST'])
@login_required
@admin_required
def admin_delete_lesson_content(lesson_id):
    mongo.db.lessons.update_one(
        {'_id': ObjectId(lesson_id)},
        {'$unset': {'content_file': '', 'content_file_path': '', 'lesson_notes': ''}}
    )
    flash('Lesson content removed.', 'success')
    return redirect(url_for('admin_lesson_content', lesson_id=lesson_id))

# ═══════════════════ FILE DOWNLOAD ═══════════════════

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/download/apk')
def download_apk():
    apk_path = os.path.join(os.path.dirname(__file__), 'mobile', 'app-release.apk')
    if os.path.exists(apk_path):
        return send_from_directory(os.path.dirname(apk_path), 'app-release.apk',
                                 as_attachment=True, download_name='HarshaBhaiLearning.apk')
    flash('APK not yet built.', 'warning')
    return redirect(url_for('index'))

# ═══════════════════ API ROUTES FOR MOBILE ═══════════════════

def jwt_required_api(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get('Authorization', '')
        if auth_header.startswith('Bearer '):
            token = auth_header[7:]
        if not token:
            token = request.args.get('token')
        if not token:
            return jsonify({'error': 'Authentication required'}), 401
        try:
            data = jwt.decode(token, Config.JWT_SECRET, algorithms=['HS256'])
            user = User.get_by_id(mongo, data['user_id'])
            if not user:
                return jsonify({'error': 'User not found'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expired'}), 401
        except:
            return jsonify({'error': 'Invalid token'}), 401
        return f(user, *args, **kwargs)
    return decorated

@app.route('/api/login', methods=['POST'])
@limiter.limit("10 per minute")
def api_login():
    data = request.get_json()
    username = sanitize_input(data.get('username', ''))
    password = data.get('password', '')
    if not username or not password:
        return jsonify({'success': False, 'message': 'Credentials required'}), 400
    user = User.verify_password(mongo, username, password)
    if user and user.is_active():
        token = jwt.encode({
            'user_id': user.id,
            'exp': datetime.utcnow() + timedelta(days=30)
        }, Config.JWT_SECRET, algorithm='HS256')
        return jsonify({
            'success': True,
            'token': token,
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.role,
                'is_premium': user.is_premium,
                'exam_passed': user.exam_passed,
                'batch_progress': user.batch_progress
            }
        })
    return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/courses', methods=['GET'])
@jwt_required_api
def api_courses(user):
    courses = Course.get_all(mongo)
    result = [{
        'id': str(c['_id']), 'title': c['title'], 'slug': c['slug'],
        'description': c['description'], 'icon': c.get('icon', ''),
        'total_lessons': c.get('total_lessons', 0)
    } for c in courses if c['slug'] == 'batch-scripting' or user.is_admin()]
    return jsonify({'courses': result})

@app.route('/api/lessons/<course_slug>', methods=['GET'])
@jwt_required_api
def api_lessons(user, course_slug):
    if course_slug != 'batch-scripting' and not user.is_admin():
        return jsonify({'error': 'Only batch scripting available'}), 403
    course = Course.get_by_slug(mongo, course_slug)
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    all_lessons = Lesson.get_by_course(mongo, str(course['_id']))
    access = StudentAccess.get_access(mongo, user.id)
    unlocked = access.get('unlocked_lessons', [])
    lessons = [l for l in all_lessons if str(l['_id']) in unlocked or user.is_admin()]
    result = []
    for l in lessons:
        quiz = LessonQuiz.get_quiz(mongo, str(l['_id']))
        result.append({
            'id': str(l['_id']), 'title': l['title'], 'module': l.get('module', ''),
            'youtube_id': l.get('youtube_id', ''), 'youtube_url': l.get('youtube_url', ''),
            'order': l.get('order', 0), 'duration': l.get('duration', ''),
            'has_quiz': quiz is not None
        })
    return jsonify({'lessons': result, 'total': len(result)})

@app.route('/api/progress', methods=['GET'])
@jwt_required_api
def api_progress(user):
    courses = Course.get_all(mongo)
    result = {}
    for c in courses:
        cid = str(c['_id'])
        p = Progress.get_user_progress(mongo, user.id, cid)
        result[c['slug']] = {'percentage': p.get('percentage', 0), 'completed': len(p.get('completed', []))}
    access = StudentAccess.get_access(mongo, user.id)
    return jsonify({
        'progress': result,
        'exam_passed': user.exam_passed,
        'batch_progress': user.batch_progress,
        'unlocked_lessons': len(access.get('unlocked_lessons', [])),
        'passed_quizzes': len(access.get('passed_quizzes', []))
    })

@app.route('/api/quiz/<lesson_id>', methods=['GET'])
@jwt_required_api
def api_quiz(user, lesson_id):
    if not StudentAccess.is_lesson_unlocked(mongo, user.id, lesson_id) and not user.is_admin():
        return jsonify({'error': 'Lesson not unlocked'}), 403
    quiz = LessonQuiz.get_quiz(mongo, lesson_id)
    if not quiz:
        return jsonify({'error': 'No quiz'}), 404
    result = {
        'lesson_id': lesson_id,
        'total_points': quiz.get('total_points', 10),
        'questions': [{'id': q['id'], 'question': q['question'], 'options': q['options'], 'points': q.get('points', 2)}
                     for q in quiz.get('questions', [])]
    }
    return jsonify(result)

@app.route('/api/quiz/<lesson_id>/submit', methods=['POST'])
@jwt_required_api
def api_quiz_submit(user, lesson_id):
    data = request.get_json()
    answers = data.get('answers', {})
    quiz = LessonQuiz.get_quiz(mongo, lesson_id)
    if not quiz:
        return jsonify({'error': 'No quiz'}), 404
    score = 0
    for q in quiz.get('questions', []):
        qid = str(q['id'])
        if qid in answers and int(answers[qid]) == q['correct']:
            score += q.get('points', 2)
    total = quiz.get('total_points', 10)
    attempt = QuizAttempt.submit(mongo, user.id, lesson_id, answers, score, total)
    return jsonify({
        'success': True,
        'score': score,
        'total': total,
        'percentage': attempt['percentage'],
        'passed': attempt['passed']
    })

@app.route('/api/settings', methods=['GET'])
def api_settings():
    s = Settings.get_all_settings(mongo)
    return jsonify({
        'site_name': s.get('site_name', 'Harsha Bhai Learning'),
        'certificate_price': s.get('certificate_price', '₹999'),
        'contact_email': s.get('contact_email', ''),
        'daily_update': s.get('daily_update', '')
    })

@app.route('/api/health', methods=['GET'])
def api_health():
    return jsonify({'status': 'ok', 'version': '2.0-admin-gated', 'app': 'Harsha Bhai Learning'})

# ═══════════════════ SEED ON STARTUP ═══════════════════

def seed_initial_data():
    with app.app_context():
        try:
            Course.seed_courses(mongo)
            Settings.seed_defaults(mongo)
            from seed_exam_data import EXAM_SETS
            Exam.seed_exams(mongo)
            LessonQuiz.seed_all_quizzes(mongo)
            print("[OK] Database seeded!")
        except Exception as e:
            print(f"! Seed warning: {e}")

if __name__ == '__main__':
    seed_initial_data()
    port = int(os.getenv('PORT', 5000))
    print(f"\n  [RUNNING] Harsha Bhai Learning on http://localhost:{port}")
    print(f"  [ADMIN]   http://localhost:{port}/admin")
    print(f"  [COURSES] http://localhost:{port}/courses\n")
    socketio.run(app, host='0.0.0.0', port=port, debug=True, allow_unsafe_werkzeug=True, log_output=False)
