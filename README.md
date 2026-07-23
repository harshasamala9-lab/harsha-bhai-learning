# Harsha Bhai Learning - Programmar

Complete learning platform for Batch Scripting, Python, and Shell Scripting.

## Features

- **📚 Course Platform** - 46 Batch Scripting lessons + Python + Shell Scripting
- **🎥 Video Tutorials** - YouTube-embedded lessons from Automate With Rakesh
- **💻 Code Lab** - Online code editor with Monaco Editor + Docker sandbox execution
- **📝 Exam System** - 10 paper sets, 50 questions, write-only answers, anti-cheat
- **🔐 Full Auth** - JWT login/register, role-based admin control
- **📊 Admin Panel** - User management, exam grading, daily reports, settings
- **🚫 Anti-Cheat** - Tab switch detection, fullscreen required, no copy/paste
- **📱 Android APK** - Downloadable APK with Termux terminal integration
- **📄 File Upload** - Students can upload answer files for exams
- **🏆 Premium Certificates** - Paid certificates, admin-controlled

## Quick Start

### Prerequisites
- Python 3.12+
- MongoDB (local, Docker, or Atlas)
- yt-dlp (for video downloads)

### Installation

```bash
# 1. Install Python packages
pip install -r requirements.txt

# 2. Start MongoDB (choose one):
# Option A: Docker
docker run -d -p 27017:27017 -v mongodb_data:/data/db mongo:7

# Option B: Install MongoDB locally
# https://www.mongodb.com/try/download/community

# Option C: Use MongoDB Atlas (free cloud)

# 3. Update .env with your MongoDB URI
# MONGO_URI=mongodb://localhost:27017/harsha_bhai_learning

# 4. Seed the database
python seed_data.py

# 5. Run the app
python run.py
```

### Access

| URL | Description |
|-----|-------------|
| http://localhost:5000 | Homepage |
| http://localhost:5000/register | Create account |
| http://localhost:5000/login | Login |
| http://localhost:5000/admin | Admin panel |

### Admin Login
- Username: `harsha_bhai`
- Password: `Admin@123`

## Download Videos

To download all 46 batch scripting videos from YouTube:

```bash
# Install yt-dlp
pip install yt-dlp

# Run downloader
python download_videos.py
```

Videos are saved to `static/videos/` organized by module.

## Build APK

### Method 1: Build from source
Prerequisites: Node.js, Android Studio, Android SDK

```bash
cd mobile
npm install
npx cap sync android
npx cap open android
# In Android Studio: Build → Build APK(s)
```

### Method 2: Use PWA2APK
1. Deploy the website to a server
2. Use https://www.pwabuilder.com/ to generate APK
3. Upload the APK to `mobile/app-release.apk`

## Project Structure

```
harsha_bhai_learning/
├── app.py                    # Main Flask application
├── config.py                 # Configuration
├── models.py                 # MongoDB document models
├── extensions.py             # Flask extensions
├── seed_data.py              # Seed lessons into DB
├── seed_exam_data.py         # 50 exam questions
├── download_videos.py        # YouTube video downloader
├── run.py                    # Development server
├── setup.bat                 # Windows setup script
├── build_apk.bat             # APK build script
├── docker-compose.yml        # Docker setup
├── Dockerfile                # Flask container
├── .env                      # Environment variables
├── requirements.txt          # Python dependencies
├── routes/                   # (reserved for route organization)
├── services/
│   └── sandbox.py            # Code execution sandbox
├── templates/
│   ├── base.html             # Main layout with Tailwind CSS
│   ├── index.html            # Landing page with animations
│   ├── dashboard.html        # User dashboard
│   ├── lab.html              # Code Lab (Monaco editor)
│   ├── auth/                 # Login/Register/Profile
│   ├── courses/              # Course list, view, lesson
│   ├── exam/                 # Exam list, take, submitted
│   ├── admin/                # Admin panel, users, exams, settings
│   └── errors/               # 404, 403, 500 pages
├── static/
│   ├── css/                  # Stylesheets
│   ├── js/                   # JavaScript
│   ├── videos/               # Downloaded videos
│   └── img/                  # Images
├── uploads/
│   └── answers/              # Exam answer file uploads
└── mobile/                   # Capacitor APK source
    ├── www/                  # Web files for APK
    ├── package.json          # Capacitor config
    └── capacitor.config.json # Capacitor settings
```

## Course Unlock Flow

```
1. Batch Scripting (free)
   ↓ Complete 100%
2. Take Exam (10 sets, 50 questions)
   ↓ Pass with 70%+
3. Python Programming (unlocked)
   ↓ Complete 100%
4. Take Python Exam
   ↓ Pass
5. Shell Scripting (unlocked)
```

## Exam System

- 10 paper sets × 5 questions = 50 total questions
- Write-only answers (no MCQs, no copy-paste)
- 60-minute timer per set
- Anti-cheat: tab switch detection, fullscreen required
- Admin corrects answers manually
- Pass mark: 70% (configurable)
- Premium certificate after passing

## Security

- JWT-based authentication
- Password hashing with bcrypt
- CSRF protection on all forms
- Rate limiting on login (5 attempts/min)
- Admin-only routes
- Docker sandbox isolation for code execution
- Input sanitization
- File upload validation

## Daily Updates

Admin can post daily updates visible to all students on every page. Use the Settings panel to manage updates.
