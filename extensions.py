import os
import json
import atexit
import threading
from datetime import datetime

from flask_pymongo import PyMongo
from flask_login import LoginManager
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from flask_wtf.csrf import CSRFProtect
from flask_socketio import SocketIO
from flask_cors import CORS
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError

mongo = PyMongo()
login_manager = LoginManager()
limiter = Limiter(key_func=get_remote_address)
csrf = CSRFProtect()
socketio = SocketIO()
cors = CORS()

_fallback_client = None
_fallback_db = None
_persistence_file = None
_save_timer = None

def get_db(app):
    global _fallback_db, _fallback_client, _persistence_file, _save_timer

    if _fallback_db is not None:
        return _fallback_db

    import mongomock
    _fallback_client = mongomock.MongoClient()
    _fallback_db = _fallback_client['harsha_bhai_learning']

    _is_vercel = os.environ.get('VERCEL', '') == '1' or os.environ.get('VERCEL_ENV', '') != '' or not os.access('.', os.W_OK)
    if _is_vercel:
        _persistence_file = '/tmp/db_fallback.json'
    else:
        base_dir = os.path.dirname(os.path.abspath(__file__)) if '__file__' in dir() else '.'
        _persistence_file = os.path.join(base_dir, 'instance', 'db_fallback.json')
    try:
        os.makedirs(os.path.dirname(_persistence_file), exist_ok=True)
    except OSError:
        _persistence_file = None

    load_persisted_data(_fallback_db, _persistence_file)

    if _persistence_file:
        def auto_save():
            global _save_timer
            if _fallback_db and _persistence_file:
                save_persisted_data(_fallback_db, _persistence_file)
            _save_timer = threading.Timer(30.0, auto_save)
            _save_timer.daemon = True
            _save_timer.start()

        _save_timer = threading.Timer(30.0, auto_save)
        _save_timer.daemon = True
        _save_timer.start()

        atexit.register(lambda: save_persisted_data(_fallback_db, _persistence_file))

    return _fallback_db


def load_persisted_data(db, filepath):
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for collection_name, documents in data.items():
                if documents:
                    col = db[collection_name]
                    col.delete_many({})
                    for doc in documents:
                        if '_id' in doc:
                            doc['_id'] = str(doc['_id'])
                        for time_field in ['created_at', 'updated_at', 'submitted_at', 'graded_at', 'timestamp', 'last_login']:
                            if time_field in doc and doc[time_field] and isinstance(doc[time_field], str):
                                try:
                                    doc[time_field] = datetime.fromisoformat(doc[time_field])
                                except:
                                    pass
                        try:
                            col.insert_one(doc)
                        except:
                            pass
            print(f"  [OK] Loaded persisted data")
    except Exception as e:
        print(f"  [!] Could not load persisted data: {e}")


def save_persisted_data(db, filepath):
    try:
        if db is None:
            return
        collections = db.list_collection_names()
        data = {}
        for col_name in collections:
            docs = list(db[col_name].find({}))
            serializable = []
            for doc in docs:
                d = {}
                for k, v in doc.items():
                    if isinstance(v, datetime):
                        d[k] = v.isoformat()
                    elif not isinstance(v, (str, int, float, bool, list, dict, type(None))):
                        d[k] = str(v)
                    else:
                        d[k] = v
                serializable.append(d)
            if serializable:
                data[col_name] = serializable
        if data:
            os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, default=str)
    except Exception as e:
        print(f"  [!] Could not save persisted data: {e}")


def close_db():
    global _save_timer
    if _save_timer:
        _save_timer.cancel()
    if _fallback_db and _persistence_file:
        save_persisted_data(_fallback_db, _persistence_file)
