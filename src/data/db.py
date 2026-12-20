import sqlite3
import json
from pathlib import Path

# DB file location under data/
DB_DIR = Path(__file__).resolve().parent.parent.parent / "data"
DB_PATH = DB_DIR / "smarthire.db"

def get_db_connection():
    """Returns a connection to the SQLite database, with row factory enabled."""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes database tables if they do not exist."""
    # Ensure data directory exists
    DB_DIR.mkdir(parents=True, exist_ok=True)
    
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        # 1. Users table
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
        """)
        
        # 2. Resumes table (metadata + extracted text)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            filename TEXT NOT NULL,
            extracted_text TEXT NOT NULL,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
        """)
        
        # 3. Results table (category + recommendations)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER,
            category TEXT NOT NULL,
            recommendations TEXT, -- Store JSON representation of matches
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (resume_id) REFERENCES resumes (id)
        )
        """)
        conn.commit()

def create_user(name: str, email: str) -> int:
    """Creates a user and returns their ID. If email exists, returns existing user ID."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            # User already exists, retrieve ID
            cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
            row = cursor.fetchone()
            return row["id"] if row else None

def save_resume(user_id: int, filename: str, extracted_text: str) -> int:
    """Saves resume details to the database and returns the resume ID."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO resumes (user_id, filename, extracted_text) VALUES (?, ?, ?)",
            (user_id, filename, extracted_text)
        )
        conn.commit()
        return cursor.lastrowid

def save_result(resume_id: int, category: str, recommendations_data=None) -> int:
    """Saves the classification and recommendation results to the database."""
    recs_str = json.dumps(recommendations_data) if recommendations_data is not None else None
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO results (resume_id, category, recommendations) VALUES (?, ?, ?)",
            (resume_id, category, recs_str)
        )
        conn.commit()
        return cursor.lastrowid

def get_latest_results(limit: int = 5):
    """Retrieves the latest prediction results for display on the dashboard."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT u.name, u.email, r.filename, res.category, res.recommendations, res.created_at
            FROM results res
            JOIN resumes r ON res.resume_id = r.id
            JOIN users u ON r.user_id = u.id
            ORDER BY res.created_at DESC
            LIMIT ?
        """, (limit,))
        return [dict(row) for row in cursor.fetchall()]
