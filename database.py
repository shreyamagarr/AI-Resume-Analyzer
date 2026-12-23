


import sqlite3
import bcrypt
import os

DATABASE_NAME = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "resume_analyzer.db"
)


def get_connection():
    return sqlite3.connect(DATABASE_NAME)



def create_tables():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user'
        )
    """)

    # Add role column to existing database if missing
    cursor.execute("PRAGMA table_info(users)")
    columns = [column[1] for column in cursor.fetchall()]

    if "role" not in columns:
        cursor.execute("""
            ALTER TABLE users
            ADD COLUMN role TEXT NOT NULL DEFAULT 'user'
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            ats_score REAL,
            similarity REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS resume_uploads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            file_name TEXT NOT NULL,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    conn.commit()
    conn.close()


def register_user(username, email, password):

    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:
        cursor.execute("""
            INSERT INTO users (username, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (username, email, hashed_password, "user"))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def login_user(email, password):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username, password, role FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        if bcrypt.checkpw(password.encode("utf-8"), user[2]):
            return {
                "id": user[0],
                "username": user[1],
                "role": user[3]
            }

    return None


def make_admin(email):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE users
        SET role = 'admin'
        WHERE email = ?
    """, (email,))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    return updated > 0

def get_analysis_history(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ats_score, similarity, matched_skills,
               missing_skills, created_at
        FROM analysis_history
        WHERE user_id = ?
        ORDER BY created_at DESC
    """, (user_id,))

    records = cursor.fetchall()
    conn.close()

    return records


def get_total_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def get_total_uploads():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM resume_uploads")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def get_total_analyses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM analysis_history")
    total = cursor.fetchone()[0]
    conn.close()
    return total


def get_all_upload_details():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT users.username, users.email,
               resume_uploads.file_name,
               resume_uploads.uploaded_at
        FROM resume_uploads
        JOIN users ON users.id = resume_uploads.user_id
        ORDER BY resume_uploads.uploaded_at DESC
    """)

    records = cursor.fetchall()
    conn.close()
    return records


